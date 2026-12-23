#!/usr/bin/env python3
"""Repository, PWA and inline JavaScript sanity checks for Urban Life 3D."""
from pathlib import Path
import json
import os
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
required = ["index.html", "manifest.webmanifest", "sw.js", "README.md", "icon.svg"]
missing = [name for name in required if not (ROOT / name).is_file()]
if missing:
    print("Missing files:", ", ".join(missing))
    sys.exit(1)

try:
    manifest = json.loads((ROOT / "manifest.webmanifest").read_text(encoding="utf-8"))
    assert manifest.get("name") == "Urban Life 3D"
    for icon in manifest.get("icons", []):
        assert (ROOT / icon["src"].removeprefix("./")).is_file(), f"Missing PWA icon: {icon['src']}"
except Exception as exc:
    print(f"Invalid manifest: {exc}")
    sys.exit(1)

html = (ROOT / "index.html").read_text(encoding="utf-8")
android_html_path = ROOT / "app/src/main/assets/index.html"
if not android_html_path.is_file():
    print("Android game HTML asset is missing")
    sys.exit(1)
android_html = android_html_path.read_text(encoding="utf-8")
cdn_import = "import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js';"
local_import = "import * as THREE from './three.module.js';"
cdn_rgbe_import = "import { RGBELoader } from 'https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/loaders/RGBELoader.js';"
local_rgbe_import = "import { RGBELoader } from './RGBELoader.js';"
if html.count(cdn_import) != 1 or local_import in html:
    print("Browser demo must use the CDN Three.js import")
    sys.exit(1)
expected_android_html = html.replace(cdn_import, local_import, 1).replace(cdn_rgbe_import, local_rgbe_import, 1)
if android_html != expected_android_html:
    print("Android game HTML must match the browser scene and use the local Three.js bundle")
    sys.exit(1)

asset_script = ROOT / "tools/download_assets.sh"
license_doc = ROOT / "ASSET_LICENSES.md"
if not asset_script.is_file() or not license_doc.is_file():
    print("Licensed asset pipeline or license register is missing")
    sys.exit(1)
asset_script_text = asset_script.read_text(encoding="utf-8")
extended_script_text = (ROOT / "tools/download_extended_assets.py").read_text(encoding="utf-8")
workflow_text = (ROOT / ".github/workflows/android-apk.yml").read_text(encoding="utf-8")
if "RGBELoader.js" not in workflow_text or "urban_street_01_2k.hdr" not in extended_script_text:
    print("Offline HDR loader or Poly Haven HDRI download is missing")
    sys.exit(1)
if "download_extended_assets.py" not in asset_script_text:
    print("Extended CC0 asset downloader is not wired into the build")
    sys.exit(1)
if "playProceduralFootstep" not in html:
    print("Procedural surface footsteps are missing")
    sys.exit(1)
if "startProceduralAmbience" not in html or "AudioContext" not in html:
    print("Offline procedural ambience is missing")
    sys.exit(1)

if "drawMiniMap" not in html or "miniMap" not in html or "requestAnimationFrame(animate)" not in html:
    print("Poltava live mini-map is missing or detached from the game loop")
    sys.exit(1)

for feature, tokens in {
    "360-degree orbit camera": ("cameraPointers", "pitch=THREE.MathUtils.clamp", "cameraDistance", "pointermove"),
    "humanoid player model": ("armPivots", "legPivots", "backpack", "eyeMat", "CapsuleGeometry"),
    "movement physics": ("worldColliders", "velocity.y-=20*dt", "grounded", "inputX*maxSpeed"),
    "jump action": ('id="jump"', "velocity.y=7.1"),
    "Poltava street details": ("function crosswalk", "crosswalk(0,-19", "РАЙОН КРУГЛОЇ ПЛОЩІ"),
}.items():
    if not all(token in html for token in tokens):
        print(f"Missing gameplay feature: {feature}")
        sys.exit(1)
if "Math.floor(Number(minutes)||0)" not in html:
    print("Game clock must display rounded integer minutes")
    sys.exit(1)
if "document.addEventListener('pointerdown',cameraPointerDown,{capture:true,passive:false})" not in html or "yaw-=dx*.010" not in html:
    print("Full-screen 360-degree touch orbit is not active")
    sys.exit(1)
if "sprintMode" not in html or 'id="sprint"' not in html:
    print("Mobile sprint control is missing")
    sys.exit(1)
if "addScaledVector(cameraDirection,safeDistance)" not in html:
    print("Camera obstacle avoidance is missing")
    sys.exit(1)

for required_asset in (
    "asphalt_03",
    "cobblestone_01",
    "brick_wall_006",
    "concrete",
    "clay_roof_tiles_02",
    "plastered_wall",
    "wood_planks",
    "leafy_grass",
    "pavement_02",
    "gravel",
    "_2k.jpg",
    "sha256sum",
    "4545073dfe82620e6ebaf4173121d79f39f48e3f",
    "207 models",
    "models/poltava",
    "catalogo.json",
    "LICENSE-CC0-1.0.txt",
    "GLTFLoader.js",
    "ASSET_SHA256SUMS.txt",
):
    if required_asset not in asset_script_text:
        print(f"Asset pipeline is missing: {required_asset}")
        sys.exit(1)

if "1dd8e932402deb82422920df2e7fd079391e55d3" not in extended_script_text:
    print("Extended CC0 source revision is not pinned")
    sys.exit(1)
if "suburbanBlocks" not in html or "extras/suburban/" not in html or "extras/roads/light-curved" not in html or "extras/nature/tree" not in html:
    print("Expanded city, road and vegetation models are not used in the scene")
    sys.exit(1)
if "cityModelCache" not in html or "getCityModel(file)" not in html:
    print("Shared GLTF asset cache is missing")
    sys.exit(1)
if "pedestrians" not in html or "pedestrianPalette" not in html:
    print("Pedestrian simulation is missing")
    sys.exit(1)
for slug in ("plastered_wall", "wood_planks", "leafy_grass", "pavement_02", "gravel"):
    if f"loadPoltavaPbr('{slug.split('_')[0]}'" not in html and slug not in html:
        print(f"Missing PBR surface integration: {slug}")
        sys.exit(1)

if os.environ.get('REQUIRE_BUNDLED_ASSETS') == '1':
    asset_root = ROOT / "app/src/main/assets"
    model_refs = set(re.findall(r"loadLocal(?:CityProps|VehicleModel)\('([^']+)'", html))
    missing_models = [name for name in sorted(model_refs) if not (asset_root / "models" / f"{name}.glb").is_file()]
    if missing_models:
        print("Referenced GLB assets are missing:", ", ".join(missing_models))
        sys.exit(1)
    catalog_path = asset_root / "models/poltava/catalogo.json"
    if not catalog_path.is_file():
        print("Pinned Poltava model catalog is missing")
        sys.exit(1)
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    if len(catalog) != 207:
        print(f"Expected 207 city kit models, found {len(catalog)}")
        sys.exit(1)
    hdri_manifest_path = asset_root / "hdr/hdri-manifest.json"
    if not hdri_manifest_path.is_file() or len(list((asset_root / "hdr").glob("*.hdr"))) != 4:
        print("Four licensed HDR environments are required")
        sys.exit(1)
    extra_manifest_path = asset_root / "models/extras/asset-manifest.json"
    if not extra_manifest_path.is_file():
        print("Extended CC0 model manifest is missing")
        sys.exit(1)
    extra_manifest = json.loads(extra_manifest_path.read_text(encoding="utf-8"))
    if extra_manifest.get("model_count", 0) < 280:
        print("Extended CC0 model library is incomplete")
        sys.exit(1)
    extra_refs = {name for name in re.findall(r"loadLocalCityProps\('(extras/[^']+)'", html) if not name.endswith("/")}
    missing_extra = [name for name in sorted(extra_refs) if not (asset_root / "models" / f"{name}.glb").is_file()]
    if missing_extra:
        print("Referenced extended GLB assets are missing:", ", ".join(missing_extra))
        sys.exit(1)
    for license_file in ("README.md", "buildings-kenney-city-kit-suburban-License.txt", "buildings-kenney-modular-buildings-License.txt", "props-kenney-city-kit-roads-License.txt"):
        if not (asset_root / "models/extras/licenses" / license_file).is_file():
            print(f"Missing extended asset license evidence: {license_file}")
            sys.exit(1)
    pbr_refs = re.findall(r"loadPoltavaPbr\('([^']+)'\s*,\s*'([^']+)'", html)
    for _material, slug in pbr_refs:
        for suffix in ("diff", "nor_gl", "rough"):
            texture = asset_root / "textures" / slug / f"{slug}_{suffix}_2k.jpg"
            if not texture.is_file():
                print(f"Missing PBR map: {texture}")
                sys.exit(1)


if "poltava/comercial/restaurante" not in html or "poltava/publicos/museu" not in html or "poltava/residencial/predio_alto" not in html:
    print("Curated Poltava GLB models are not connected to the scene")
    sys.exit(1)

for landmark in ("КРУГЛА ПЛОЩА", "КОРПУСНИЙ САД", "БІЛА АЛЬТАНКА", "ВОРСКЛИ"):
    if landmark not in html:
        print(f"Missing Poltava landmark: {landmark}")
        sys.exit(1)
if local_import not in android_html or local_rgbe_import not in android_html:
    print("Three.js must be loaded from the local Android asset bundle")
    sys.exit(1)
match = re.search(r'<script\s+type="module">([\s\S]*?)</script>', html)
if not match:
    print("Inline module script not found")
    sys.exit(1)

with tempfile.NamedTemporaryFile("w", suffix=".mjs", encoding="utf-8") as script:
    script.write(match.group(1))
    script.flush()
    try:
        subprocess.run(["node", "--check", script.name], check=True)
    except FileNotFoundError:
        print("Node.js is required for JavaScript syntax validation")
        sys.exit(1)
    except subprocess.CalledProcessError:
        sys.exit(1)

print("Urban Life 3D repository, PWA manifest and JavaScript syntax: OK")
