#!/usr/bin/env bash
set -euo pipefail

ROOT="app/src/main/assets/textures"
BASE="https://dl.polyhaven.org/file/ph-assets/Textures/jpg/2k"
mkdir -p "$ROOT/asphalt_03" "$ROOT/cobblestone_01"

download_set() {
  local slug="$1"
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

(
  cd app/src/main/assets
  find textures -type f -name '*.jpg' -print0 | sort -z | xargs -0 sha256sum > ASSET_SHA256SUMS.txt
)
echo "Downloading CC0 vehicle models and loader..."
mkdir -p app/src/main/assets/models
curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 180 \
  "https://www.innerscene.com/api/library/low-poly-city-car-6f062e21/download" \
  --output app/src/main/assets/models/low-poly-city-car.glb
curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 180 \
  "https://www.innerscene.com/api/library/low-poly-city-bus-49c04273/download" \
  --output app/src/main/assets/models/low-poly-city-bus.glb
test -s app/src/main/assets/models/low-poly-city-car.glb
test -s app/src/main/assets/models/low-poly-city-bus.glb
python3 - <<'PY'
from pathlib import Path
for filename in ("low-poly-city-car.glb", "low-poly-city-bus.glb"):
    path = Path("app/src/main/assets/models") / filename
    with path.open("rb") as stream:
        header = stream.read(12)
    if len(header) != 12 or header[:4] != b"glTF":
        raise SystemExit(f"Invalid GLB header: {filename}")
    version = int.from_bytes(header[4:8], "little")
    declared_size = int.from_bytes(header[8:12], "little")
    if version != 2 or declared_size != path.stat().st_size:
        raise SystemExit(f"Invalid GLB version/length: {filename}")
    print(f"Validated {filename}: glTF {version}, {declared_size} bytes")
PY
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
  find models -type f -name '*.glb' -print0 | sort -z | xargs -0 sha256sum >> ASSET_SHA256SUMS.txt
  sha256sum GLTFLoader.js >> ASSET_SHA256SUMS.txt
)
ls -lh app/src/main/assets/models app/src/main/assets/GLTFLoader.js
echo "CC0 vehicle models and local GLTF loader: OK"
