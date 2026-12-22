#!/usr/bin/env python3
"""Small repository sanity check for Urban Life 3D assets."""
from pathlib import Path
import json, sys
ROOT = Path(__file__).resolve().parents[1]
required = ["index.html", "manifest.webmanifest", "sw.js", "README.md"]
missing = [name for name in required if not (ROOT / name).is_file()]
try:
    manifest = json.loads((ROOT / "manifest.webmanifest").read_text(encoding="utf-8"))
    assert manifest.get("name") == "Urban Life 3D"
except Exception as exc:
    print(f"Invalid manifest: {exc}")
    sys.exit(1)
if missing:
    print("Missing files:", ", ".join(missing))
    sys.exit(1)
print("Urban Life 3D repository structure: OK")
