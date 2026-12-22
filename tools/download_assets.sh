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
echo "Downloading CC0 vehicle models and loader..."
mkdir -p app/src/main/assets/models
curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 180 \
  "https://www.innerscene.com/api/library/low-poly-city-car-6f062e21/download" \
  --output app/src/main/assets/models/low-poly-city-car.glb
curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 180 \
  "https://www.innerscene.com/api/library/low-poly-city-bus-49c04273/download" \
  --output app/src/main/assets/models/low-poly-city-bus.glb
curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 180 \
  "https://www.innerscene.com/api/library/low-poly-city-bench-5709bcd8/download" \
  --output app/src/main/assets/models/low-poly-city-bench.glb
curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 180 \
  "https://www.innerscene.com/api/library/low-poly-city-hydrant-f8c0a817/download" \
  --output app/src/main/assets/models/low-poly-city-hydrant.glb
curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 180 \
  "https://www.innerscene.com/api/library/low-poly-city-bin-12f8624d/download" \
  --output app/src/main/assets/models/low-poly-city-bin.glb
curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 180 \
  "https://www.innerscene.com/api/library/low-poly-city-apartment-building-low-24631848/download" \
  --output app/src/main/assets/models/low-poly-city-apartment-building-low.glb
curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 180 \
  "https://www.innerscene.com/api/library/low-poly-city-office-building-low-fdbb611c/download" \
  --output app/src/main/assets/models/low-poly-city-office-building-low.glb
curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 180 \
  "https://www.innerscene.com/api/library/low-poly-character-casual-female-walking-static-befaef7b/download" \
  --output app/src/main/assets/models/low-poly-character-casual-female-walking-static.glb
curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 180 \
  "https://www.innerscene.com/api/library/low-poly-city-bus-stop-9362e786/download" \
  --output app/src/main/assets/models/low-poly-city-bus-stop.glb
curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 180 \
  "https://www.innerscene.com/api/library/low-poly-city-traffic-light-94ebd054/download" \
  --output app/src/main/assets/models/low-poly-city-traffic-light.glb
curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 180 \
  "https://www.innerscene.com/api/library/low-poly-city-tree-80877d8e/download" \
  --output app/src/main/assets/models/low-poly-city-tree.glb
curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 180 \
  "https://www.innerscene.com/api/library/low-poly-city-street-lamp-f1b98623/download" \
  --output app/src/main/assets/models/low-poly-city-street-lamp.glb
curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 180 \
  "https://www.innerscene.com/api/library/studio-apartment-30-m2-furnished-f79ca82c/download" \
  --output app/src/main/assets/models/studio-apartment-30-m2-furnished.glb
curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 180 \
  "https://www.innerscene.com/api/library/bus-shelter-90077332/download" \
  --output app/src/main/assets/models/bus-shelter.glb
test -s app/src/main/assets/models/low-poly-city-car.glb
test -s app/src/main/assets/models/low-poly-city-bus.glb
python3 - <<'PY'
from pathlib import Path
for filename in (
    "low-poly-city-car.glb",
    "low-poly-city-bus.glb",
    "low-poly-city-bench.glb",
    "low-poly-city-hydrant.glb",
    "low-poly-city-bin.glb",
    "low-poly-city-apartment-building-low.glb",
    "low-poly-city-office-building-low.glb",
    "low-poly-character-casual-female-walking-static.glb",
    "low-poly-city-bus-stop.glb",
    "low-poly-city-traffic-light.glb",
    "low-poly-city-tree.glb",
    "low-poly-city-street-lamp.glb",
    "studio-apartment-30-m2-furnished.glb",
    "bus-shelter.glb",
):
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
echo "Downloading Kenney CC0 surface footsteps..."
mkdir -p app/src/main/assets/audio
curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 240 \
  "https://kenney.nl/media/pages/assets/impact-sounds/87b4ddecda-1677589768/kenney_impact-sounds.zip" \
  --output /tmp/kenney-impact-sounds.zip
mkdir -p /tmp/kenney-impact-sounds
unzip -q -o /tmp/kenney-impact-sounds.zip -d /tmp/kenney-impact-sounds
for surface in concrete grass carpet; do
  for index in 000 001 002 003 004; do
    file="footstep_${surface}_${index}.ogg"
    source="$(find /tmp/kenney-impact-sounds -type f -name "$file" -print -quit)"
    if [[ -z "$source" ]]; then
      echo "Missing licensed footstep sound: $file" >&2
      exit 1
    fi
    cp "$source" "app/src/main/assets/audio/$file"
  done
done
python3 - <<'PY'
from pathlib import Path
audio = Path("app/src/main/assets/audio")
for path in sorted(audio.glob("footstep_*.ogg")):
    if path.stat().st_size < 1000:
        raise SystemExit(f"Footstep sample too small: {path.name}")
print(f"Validated {len(list(audio.glob('footstep_*.ogg')))} CC0 footsteps")
if len(list(audio.glob("footstep_*.ogg"))) != 15:
    raise SystemExit("Expected 15 footstep samples")
PY
(
  cd app/src/main/assets
  find audio -type f -print0 | sort -z | xargs -0 sha256sum >> ASSET_SHA256SUMS.txt
)
echo "CC0 surface footsteps: OK"
echo "Downloading curated 207-model CC0 city kit subset..."
mkdir -p app/src/main/assets/models/poltava
while IFS= read -r source_path; do
  [[ -z "$source_path" ]] && continue
  destination="app/src/main/assets/models/poltava/${source_path#models/}"
  mkdir -p "$(dirname "$destination")"
  curl --fail --location --retry 4 --retry-all-errors --connect-timeout 20 --max-time 180 \
    "https://raw.githubusercontent.com/kayquer/kit-cidade-lowpoly/main/$source_path" \
    --output "$destination"
  test -s "$destination"
done <<'POLTAVA_MODELS'
models/comercial/feira_livre.glb
models/comercial/hotel.glb
models/comercial/loja_esquina.glb
models/comercial/mercado.glb
models/comercial/posto_combustivel.glb
models/comercial/restaurante.glb
models/mobiliario/banco_praca.glb
models/mobiliario/lixeira.glb
models/mobiliario/lixeira_seletiva.glb
models/mobiliario/ponto_onibus.glb
models/mobiliario/placa_pare.glb
models/mobiliario/poste_luz.glb
models/mobiliario/semaforo.glb
models/mobiliario/semaforo_pedestre.glb
models/publicos/escola.glb
models/publicos/hospital.glb
models/publicos/igreja_matriz.glb
models/publicos/museu.glb
models/publicos/prefeitura.glb
models/publicos/biblioteca.glb
models/residencial/casa_media.glb
models/residencial/casa_sobrado.glb
models/residencial/casas_geminadas.glb
models/residencial/conjunto_habitacional.glb
models/residencial/predio_alto.glb
models/residencial/predio_apartamentos_regular.glb
models/ruas/asfalto_faixa_pedestre.glb
models/ruas/ciclovia.glb
models/ruas/ponte.glb
models/ruas/avenida_canteiro.glb
models/parques/parque_linear.glb
models/parques/ecoparque.glb
models/veiculos/ambulancia.glb
models/veiculos/caminhao_lixo.glb
models/veiculos/taxi.glb
models/veiculos/onibus.glb
POLTAVA_MODELS
python3 - <<'PY'
from pathlib import Path
root = Path("app/src/main/assets/models/poltava")
files = sorted(root.rglob("*.glb"))
if len(files) != 36:
    raise SystemExit(f"Expected 36 Poltava kit models, found {len(files)}")
total = 0
for path in files:
    with path.open("rb") as stream:
        header = stream.read(12)
    size = path.stat().st_size
    if len(header) != 12 or header[:4] != b"glTF" or int.from_bytes(header[4:8], "little") != 2 or int.from_bytes(header[8:12], "little") != size:
        raise SystemExit(f"Invalid GLB file: {path}")
    total += size
    print(f"Validated {path.relative_to(root)}: {size} bytes")
print(f"Poltava CC0 city kit: {len(files)} models, {total} bytes")
PY
(
  cd app/src/main/assets
  find models/poltava -type f -name '*.glb' -print0 | sort -z | xargs -0 sha256sum >> ASSET_SHA256SUMS.txt
)
echo "Curated Poltava city kit: OK"
