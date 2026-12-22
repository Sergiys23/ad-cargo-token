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
  find textures -type f -name '*.jpg' -print0 | sort -z | xargs -0 sha256sum > TEXTURE_SHA256SUMS.txt
)
echo "Texture download and checksum generation: OK"
