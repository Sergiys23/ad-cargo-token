#!/usr/bin/env python3
"""Download a pinned CC0 urban environment library for URBAN LIFE 3D."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import quote
import hashlib, json, re

REPO = "petroulacl/fps-buildings-env-kit"
REV = "1dd8e932402deb82422920df2e7fd079391e55d3"
BASE = f"https://raw.githubusercontent.com/{REPO}/{REV}/"
API = f"https://api.github.com/repos/{REPO}/git/trees/{REV}?recursive=1"
OUT = Path("app/src/main/assets/models/extras")
PREFIXES = (
    "buildings/kenney-city-kit-suburban/Models/GLB format/",
    "buildings/kenney-modular-buildings/Models/GLB format/",
    "props/kenney-city-kit-roads/Models/GLB format/",
    "environment/vegetation/polypizza-stylized-nature-gltf/",
)
HDR_PATHS = (
    "environment/skyboxes/polyhaven-hdri/kloppenheim_02_puresky_2k.hdr",
    "environment/skyboxes/polyhaven-hdri/kloppenheim_06_puresky_2k.hdr",
    "environment/skyboxes/polyhaven-hdri/urban_alley_01_2k.hdr",
    "environment/skyboxes/polyhaven-hdri/urban_street_01_2k.hdr",
)
LICENSES = (
    "README.md",
    "buildings/kenney-city-kit-suburban/License.txt",
    "buildings/kenney-modular-buildings/License.txt",
    "props/kenney-city-kit-roads/License.txt",
)
def get(url):
    req = Request(url, headers={"User-Agent":"Urban-Life-3D-Asset-Bundler/1.0"})
    with urlopen(req, timeout=90) as response:
        return response.read()
tree = json.loads(get(API))
files = [x for x in tree["tree"] if x["type"] == "blob" and x["path"].endswith(".glb") and x["path"].startswith(PREFIXES)]
if len(files) < 280:
    raise SystemExit(f"Pinned asset source changed: expected >=280 GLB files, found {len(files)}")
def slugify(path):
    slug = re.sub(r"[^a-z0-9]+", "-", Path(path).stem.lower()).strip("-")
    return slug or hashlib.sha1(path.encode()).hexdigest()[:10]
def download(item):
    src = item["path"]
    if src.startswith("buildings/kenney-city-kit-suburban/"): pack = "suburban"
    elif src.startswith("buildings/kenney-modular-buildings/"): pack = "modular"
    elif src.startswith("props/kenney-city-kit-roads/"): pack = "roads"
    else: pack = "nature"
    folder = OUT / pack
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / (slugify(src) + ".glb")
    data = get(BASE + quote(src, safe="/"))
    if len(data) != item["size"] or data[:4] != b"glTF" or int.from_bytes(data[8:12], "little") != len(data):
        raise RuntimeError(f"Invalid or truncated GLB: {src}")
    target.write_bytes(data)
    return {"source":src,"file":str(target.relative_to(Path("app/src/main/assets"))),"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest(),"pack":pack}
results = []
with ThreadPoolExecutor(max_workers=10) as pool:
    futures = [pool.submit(download, item) for item in files]
    for future in as_completed(futures): results.append(future.result())
license_entries = []
for src in LICENSES:
    data = get(BASE + quote(src, safe="/"))
    dst = OUT / "licenses" / (src.replace("/", "-"))
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(data)
    license_entries.append({"source":src,"file":str(dst.relative_to(Path("app/src/main/assets"))),"sha256":hashlib.sha256(data).hexdigest()})
results.sort(key=lambda x:x["file"])
manifest = {"source":REPO,"revision":REV,"license":"CC0 / Public Domain as stated by upstream README and pack license files","model_count":len(results),"models":results,"licenses":license_entries}
(OUT / "asset-manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
with Path("app/src/main/assets/ASSET_SHA256SUMS.txt").open("a", encoding="utf-8") as stream:
    for item in results: stream.write(f"{item['sha256']}  {item['file']}\n")
    for item in license_entries: stream.write(f"{item['sha256']}  {item['file']}\n")
print(f"Downloaded and validated {len(results)} CC0 GLB models ({sum(x['bytes'] for x in results):,} bytes)")
hdri_entries = []
for src in HDR_PATHS:
    data = get(BASE + quote(src, safe="/"))
    if len(data) < 1_000_000 or not data.startswith(b"#?RADIANCE"):
        raise SystemExit(f"Invalid or truncated HDRI: {src}")
    dst = Path("app/src/main/assets/hdr") / Path(src).name
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(data)
    hdri_entries.append({"source":src,"file":str(dst.relative_to(Path("app/src/main/assets"))),"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()})
with Path("app/src/main/assets/hdr/hdri-manifest.json").open("w", encoding="utf-8") as stream:
    json.dump(hdri_entries, stream, ensure_ascii=False, indent=2)
    stream.write("\n")
with Path("app/src/main/assets/ASSET_SHA256SUMS.txt").open("a", encoding="utf-8") as stream:
    for item in hdri_entries: stream.write(f"{item['sha256']}  {item['file']}\n")
print(f"Downloaded {len(hdri_entries)} Poly Haven CC0 2K HDR environments ({sum(x['bytes'] for x in hdri_entries):,} bytes)")
