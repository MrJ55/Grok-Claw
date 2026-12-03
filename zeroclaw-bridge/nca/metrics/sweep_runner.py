#!/usr/bin/env python3
"""Sweep runner for ordered / critical / diverse presets."""

from __future__ import annotations
import json
from pathlib import Path

PRESETS = {
    "ordered": {"decay": 0.04, "success_boost": 0.25, "genes": "standard"},
    "critical": {"decay": 0.10, "success_boost": 0.10, "genes": "standard"},
    "diverse": {"decay": 0.16, "success_boost": 0.05, "genes": "diversity"},
}

def apply_preset(nca_root: str | Path, name: str):
    root = Path(nca_root)
    p = PRESETS[name]
    # write or update currents.json decay/boost and note genes variant
    currents_path = root / "field" / "currents.json"
    data = {}
    if currents_path.exists():
        data = json.loads(currents_path.read_text())
    data["decay_per_generation"] = p["decay"]
    data["success_boost"] = p["success_boost"]
    data["notes"] = f"preset={name} genes={p['genes']}"
    currents_path.write_text(json.dumps(data, indent=2))
    return p

if __name__ == "__main__":
    import sys
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    name = sys.argv[2] if len(sys.argv) > 2 else "critical"
    print(apply_preset(root, name))
