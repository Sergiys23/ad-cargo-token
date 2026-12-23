#!/usr/bin/env python3
"""Fetch a pinned, sparse CC0 city/environment library without GitHub API rate limits."""
from pathlib import Path
import hashlib, json, re, shutil, subprocess

REPO = "petroulacl/fps-buildings-env-kit"
REV = "1dd8e932402deb82422920df2e7fd079391e55d3"
TMP = Path("/tmp/urban-life-cc0-assets")
OUT = Path("app/src/main/assets/models/extras")
SPARSE = [
    "buildings/kenney-city-kit-suburban/Models/GLB format",
    "buildings/kenney-modular-buildings/Models/GLB format",
    "props/kenney-city-kit-roads/Models/GLB format",
    "environment/vegetation/polypizza-stylized-nature-gltf",
    "environment/skyboxes/polyhaven-hdri",
    "README.md",
    "buildings/kenney-city-kit-suburban/License.txt",
    "buildings/kenney-modular-buildings/License.txt",
    "props/kenney-city-kit-roads/License.txt",
]
def git(*args):
    subprocess.run(["git", "-C", str(TMP), *args], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
if TMP.exists():
    shutil.rmtree(TMP)
TMP.mkdir(parents=True)
git("init")
git("remote", "add", "origin", f"https://github.com/{REPO}.git")
git("sparse-checkout", "init", "--cone")
git("sparse-checkout", "set", *SPARSE)
git("fetch", "--depth=1", "--filter=blob:none", "origin", REV)
git("checkout", "--detach", "FETCH_HEAD")
actual = subprocess.check_output(["git", "-C", str(TMP), "rev-parse", "HEAD"], text=True).strip()
if actual != REV:
    raise SystemExit(f"Wrong upstream revision: {actual}")
PREFIXES = (
    ("buildings/kenney-city-kit-suburban/Models/GLB format/", "suburban"),
    ("buildings/kenney-modular-buildings/Models/GLB format/", "modular"),
    ("props/kenney-city-kit-roads/Models/GLB format/", "roads"),
    ("environment/vegetation/polypizza-stylized-nature-gltf/", "nature"),
)
def slugify(path):
    slug = re.sub(r"[^a-z0-9]+", "-", Path(path).stem.lower()).strip("-")
    return slug or hashlib.sha1(path.encode()).hexdigest()[:10]
results=[]
for source_prefix, pack in PREFIXES:
    source_dir=TMP/source_prefix
    files=sorted(source_dir.rglob("*.glb"))
    for src in files:
        rel=src.relative_to(TMP).as_posix()
        data=src.read_bytes()
        if len(data)<20 or data[:4]!=b"glTF" or int.from_bytes(data[8:12],"little")!=len(data):
            raise SystemExit(f"Invalid GLB: {rel}")
        target_dir=OUT/pack
        target_dir.mkdir(parents=True,exist_ok=True)
        target=target_dir/(slugify(rel)+".glb")
        target.write_bytes(data)
        results.append({"source":rel,"file":str(target.relative_to(Path("app/src/main/assets"))),"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest(),"pack":pack})
if len(results)<280:
    raise SystemExit(f"Expected >=280 pinned GLB models, found {len(results)}")
license_entries=[]
for rel in ("README.md","buildings/kenney-city-kit-suburban/License.txt","buildings/kenney-modular-buildings/License.txt","props/kenney-city-kit-roads/License.txt"):
    data=(TMP/rel).read_bytes()
    target=OUT/"licenses"/rel.replace("/","-")
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_bytes(data)
    license_entries.append({"source":rel,"file":str(target.relative_to(Path("app/src/main/assets"))),"sha256":hashlib.sha256(data).hexdigest()})
results.sort(key=lambda x:x["file"])
manifest={"source":REPO,"revision":REV,"license":"CC0 / Public Domain per upstream README and pack license files","model_count":len(results),"models":results,"licenses":license_entries}
(OUT/"asset-manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
hdri_entries=[]
for rel in sorted((TMP/"environment/skyboxes/polyhaven-hdri").glob("*.hdr")):
    data=rel.read_bytes()
    if len(data)<1_000_000 or not data.startswith(b"#?RADIANCE"):
        raise SystemExit(f"Invalid HDRI: {rel}")
    target=Path("app/src/main/assets/hdr")/rel.name
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_bytes(data)
    hdri_entries.append({"source":rel.relative_to(TMP).as_posix(),"file":str(target.relative_to(Path("app/src/main/assets"))),"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()})
if len(hdri_entries)!=4:
    raise SystemExit(f"Expected 4 pinned Poly Haven HDRIs, found {len(hdri_entries)}")
(Path("app/src/main/assets/hdr/hdri-manifest.json")).write_text(json.dumps(hdri_entries,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
with Path("app/src/main/assets/ASSET_SHA256SUMS.txt").open("a",encoding="utf-8") as stream:
    for item in results+license_entries+hdri_entries:
        stream.write(f"{item['sha256']}  {item['file']}\n")
print(f"Downloaded and validated {len(results)} pinned CC0 GLB models ({sum(x['bytes'] for x in results):,} bytes)")
print(f"Downloaded {len(hdri_entries)} Poly Haven CC0 2K HDR environments ({sum(x['bytes'] for x in hdri_entries):,} bytes)")
