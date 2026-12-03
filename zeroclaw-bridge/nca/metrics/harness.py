#!/usr/bin/env python3
"""NCA+field criticality & light-cone metrics harness.

After one or more generations, call:

  from metrics.harness import compute_metrics, write_metrics
  m = compute_metrics(nca_root, generation_id, cascade_proxy=None)
  write_metrics(nca_root, m)

cascade_proxy: optional int — number of cells that changed state or sent
messages after a controlled perturbation (for avalanche size).
"""

from __future__ import annotations
import json, os, re, hashlib
from pathlib import Path
from datetime import datetime, timezone

def _read(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return ""

def field_hypothesis_count(field_current: str) -> int:
    # crude: count lines that look like hypotheses or bullet claims
    lines = [l.strip() for l in field_current.splitlines() if l.strip()]
    hyp = [l for l in lines if l.startswith(("-", "*", "•")) or "hypothesis" in l.lower() or "error" in l.lower()]
    return max(len(hyp), 1 if "hypothesis" in field_current.lower() else 0)

def field_entropy_proxy(field_current: str) -> float:
    # normalized unique-token entropy of the field text (rough diversity)
    tokens = re.findall(r"[a-z0-9]+", field_current.lower())
    if not tokens:
        return 0.0
    from collections import Counter
    c = Counter(tokens)
    import math
    n = len(tokens)
    ent = -sum((v/n) * math.log(v/n + 1e-12) for v in c.values())
    # normalize by log(vocab) roughly
    return round(ent / (math.log(len(c) + 1) + 1e-9), 4)

def extract_final(state_c22: str) -> str | None:
    m = re.search(r"CORRECTED_FINAL\s*:\s*(\d+)", state_c22, re.I)
    if m:
        return m.group(1)
    m = re.search(r"final[:\s]+(\d+)", state_c22, re.I)
    return m.group(1) if m else None

def path_signature(currents: dict, threshold: float = 0.7) -> list[str]:
    links = currents.get("links", {})
    strong = [k for k, v in links.items() if isinstance(v, (int, float)) and v >= threshold]
    return sorted(strong)

def active_cells(cells_dir: Path) -> int:
    count = 0
    for p in cells_dir.glob("*/state.md"):
        txt = _read(p)
        if "gen:" in txt or "confidence" in txt or "VALID" in txt or "CORRECTED" in txt:
            count += 1
    return count

def compute_metrics(nca_root: str | Path, generation_id: str = "", cascade_proxy: int | None = None) -> dict:
    root = Path(nca_root)
    field_current = _read(root / "field" / "current.md")
    currents_raw = _read(root / "field" / "currents.json")
    try:
        currents = json.loads(currents_raw) if currents_raw else {}
    except Exception:
        currents = {}
    state_c22 = _read(root / "cells" / "c22" / "state.md")
    final = extract_final(state_c22)
    hyps = field_hypothesis_count(field_current)
    entropy = field_entropy_proxy(field_current)
    strong = path_signature(currents)
    act = active_cells(root / "cells")
    m = {
        "generation_id": generation_id or datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ"),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "success": final is not None,
        "corrected_final": final,
        "field_hypothesis_count": hyps,
        "field_entropy_proxy": entropy,
        "active_cells": act,
        "strong_current_links": len(strong),
        "strong_links": strong,
        "cascade_proxy": cascade_proxy,
    }
    return m

def write_metrics(nca_root: str | Path, metrics: dict, prefix: str = "metrics") -> Path:
    root = Path(nca_root)
    metrics_dir = root / "metrics"
    metrics_dir.mkdir(parents=True, exist_ok=True)
    ts = metrics.get("generation_id", datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ"))
    out = metrics_dir / f"{prefix}-{ts}.json"
    out.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    # also append to log
    log = metrics_dir / "metrics-log.jsonl"
    with log.open("a", encoding="utf-8") as f:
        f.write(json.dumps(metrics) + "\n")
    return out

if __name__ == "__main__":
    import sys
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    m = compute_metrics(root)
    p = write_metrics(root, m)
    print(json.dumps(m, indent=2))
    print("wrote", p)
