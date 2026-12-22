#!/usr/bin/env python3
"""Repository, PWA and inline JavaScript sanity checks for Urban Life 3D."""
from pathlib import Path
import json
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
if android_html != html:
    print("Root and Android game HTML assets are out of sync")
    sys.exit(1)

for landmark in ("КРУГЛА ПЛОЩА", "КОРПУСНИЙ САД", "БІЛА АЛЬТАНКА", "ВОРСКЛИ"):
    if landmark not in html:
        print(f"Missing Poltava landmark: {landmark}")
        sys.exit(1)
if "import * as THREE from './three.module.js';" not in html:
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
