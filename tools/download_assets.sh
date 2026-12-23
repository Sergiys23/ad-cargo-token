#!/usr/bin/env bash
set -euo pipefail

ROOT="app/src/main/assets/textures"
BASE="https://dl.polyhaven.org/file/ph-assets/Textures/jpg/2k"
mkdir -p "$ROOT/asphalt_03" "$ROOT/cobblestone_01"

download_set() {
  local slug="$1"
  mkdir -p "$ROOT/$slug"
  for suffix in diff nor_gl rough; do
    local file="${slug}_${suffix}_2k.jpg"
    curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 180 \
      "$BASE/$slug/$file" --output "$ROOT/$slug/$file"
    test -s "$ROOT/$slug/$file"
    echo "$ROOT/$slug/$file $(wc -c < "$ROOT/$slug/$file") bytes"
  done
}

download_set asphalt_03
download_set cobblestone_01
download_set brick_wall_006
download_set concrete
download_set clay_roof_tiles_02

(
  cd app/src/main/assets
  find textures -type f -name '*.jpg' -print0 | sort -z | xargs -0 sha256sum > ASSET_SHA256SUMS.txt
)
echo "Downloading pinned CC0 Poltava city kit (207 models)..."
CITY_KIT_COMMIT="4545073dfe82620e6ebaf4173121d79f39f48e3f"
CITY_KIT_ZIP="/tmp/kit-cidade-lowpoly.zip"
curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 300 \
  "https://github.com/kayquer/kit-cidade-lowpoly/archive/${CITY_KIT_COMMIT}.zip" \
  --output "$CITY_KIT_ZIP"
rm -rf /tmp/kit-cidade-lowpoly
mkdir -p /tmp/kit-cidade-lowpoly app/src/main/assets/models/poltava
unzip -q "$CITY_KIT_ZIP" -d /tmp/kit-cidade-lowpoly
CITY_ROOT="$(find /tmp/kit-cidade-lowpoly -mindepth 1 -maxdepth 1 -type d | head -n 1)"
test -n "$CITY_ROOT"
test -f "$CITY_ROOT/LICENSE"
test -f "$CITY_ROOT/models/catalogo.json"
cp -a "$CITY_ROOT/models/." app/src/main/assets/models/poltava/
cp "$CITY_ROOT/LICENSE" app/src/main/assets/models/poltava/LICENSE-CC0-1.0.txt
python3 - <<'PY'
import json
from pathlib import Path
root = Path("app/src/main/assets/models/poltava")
catalog = json.loads((root / "catalogo.json").read_text(encoding="utf-8"))
models = [root / (key + ".glb") for key in catalog]
missing = [str(path) for path in models if not path.is_file()]
if missing:
    raise SystemExit("Missing city-kit models: " + ", ".join(missing[:12]))
invalid = []
total = 0
for path in models:
    size = path.stat().st_size
    total += size
    with path.open("rb") as stream:
        header = stream.read(12)
    if len(header) != 12 or header[:4] != b"glTF":
        invalid.append(str(path))
        continue
    version = int.from_bytes(header[4:8], "little")
    declared = int.from_bytes(header[8:12], "little")
    if version != 2 or declared != size:
        invalid.append(str(path))
if invalid:
    raise SystemExit("Invalid GLB files: " + ", ".join(invalid[:12]))
print(f"Validated {len(models)} pinned CC0 city models, {total} bytes")
PY

echo "Downloading licensed 2K PBR surface library..."
download_pbr_2k() {
  local slug="$1"
  local dir="app/src/main/assets/textures/$slug"
  mkdir -p "$dir"
  for suffix in diff nor_gl rough; do
    local file="${slug}_${suffix}_2k.jpg"
    curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 180 \
      "https://dl.polyhaven.org/file/ph-assets/Textures/jpg/2k/$slug/$file" \
      --output "$dir/$file"
    test -s "$dir/$file"
  done
}
download_pbr_2k plastered_wall
download_pbr_2k wood_planks
download_pbr_2k leafy_grass
download_pbr_2k pavement_02
download_pbr_2k gravel
download_pbr_2k painted_plaster_wall
download_pbr_2k wood_floor
download_pbr_2k roof_tiles
download_pbr_2k rusty_metal
download_pbr_2k concrete_floor_01
download_pbr_2k grass_path_3
download_pbr_2k metal_plate
(
  cd app/src/main/assets
  find textures models/poltava -type f \( -name '*.jpg' -o -name '*.glb' -o -name 'catalogo.json' -o -name 'LICENSE-CC0-1.0.txt' \) -print0 | sort -z | xargs -0 sha256sum > ASSET_SHA256SUMS.txt
)
curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 180 \
  "https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/loaders/GLTFLoader.js" \
  --output app/src/main/assets/GLTFLoader.js
python3 - <<'PY'
from pathlib import Path
p = Path("app/src/main/assets/GLTFLoader.js")
s = p.read_text(encoding="utf-8")
if "from 'three';" not in s:
    raise SystemExit("GLTFLoader import contract changed; refusing an unpatched loader.")
s = s.replace("from 'three';", "from './three.module.js';")
p.write_text(s, encoding="utf-8")
if "from './three.module.js';" not in s:
    raise SystemExit("GLTFLoader local import patch failed.")
PY
(
  cd app/src/main/assets
  sha256sum GLTFLoader.js >> ASSET_SHA256SUMS.txt
)
echo "Downloading extended CC0 city, roads, modular buildings and vegetation library..."
python3 tools/download_extended_assets.py
echo "Pinned Poltava city kit, extended CC0 GLB library, PBR materials, HDRI and local loaders: OK"
echo "All downloaded scene assets are bundled for offline use."
