"""Paths, provenance and cell stores for X15--X19, on top of the first round's common module.

Campaign loading, the original preprocessing, LayerStudy and the batched GPU readouts come unchanged from
``new_experiments/experiments/common.py``. This module changes only where aggregates go
(``new_experiments3/results/``) and which code is hashed into manifests and finished-cell stores.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

import pandas as pd

HERE = Path(__file__).resolve().parent
NEW3 = REPO = NEW = HERE.parent
for _path in (REPO,):
    if str(_path) not in sys.path:
        sys.path.insert(0, str(_path))

from experiments import common  # noqa: E402  (new_experiments/experiments/common.py)

RESULTS = NEW3 / "results"
PLAN_X16 = HERE / "PLAN_X16.json"
REPORT_DATA = REPO / "reports" / "2026-10-21-results-analysis"
PUBLISHED_PAIRS = REPORT_DATA / "data" / "all_selected_layer_inference.csv"
FOLLOWUP_SCORES = REPO / "followup" / "results_followup" / "scores.csv"
LIBRARY = ["studies.py", "geometry.py", "fastprobe.py", "data.py", "labels.py", "extraction.py", "config.py"]
SOURCE = "en-idiom"


def code_files():
    files = sorted(HERE.glob("*.py")) + [NEW3 / "run_experiments.py", PLAN_X16] + sorted((NEW / "experiments").glob("*.py"))
    files += [REPO / "idiom_subspace" / name for name in LIBRARY]
    return [f for f in files if f.exists()]


def code_hashes():
    return {f.relative_to(REPO).as_posix(): common.text_sha256(f) for f in code_files()}


def manifest(ctx, extra=None):
    info = common.manifest(ctx, extra)
    info["code_sha256"] = code_hashes()
    return info


def finish(ctx, tables, extra=None):
    """Write aggregates (dict name -> DataFrame) and the manifest to results/<experiment>/."""
    ctx.portable.mkdir(parents=True, exist_ok=True)
    counts = {}
    for name, table in tables.items():
        if table is None:
            continue
        common.write_csv(ctx.portable / name, table)
        counts[name] = int(len(table))
    info = manifest(ctx, dict(rows=counts, **(extra or {})))
    common.write_json(ctx.portable / "MANIFEST.json", info)
    common.write_json(ctx.work / "completed.json", dict(completed_utc=common.utc(), rows=counts))
    return info


_CELL_KEYS = {}


def cells_root(ctx):
    """Finished-cell store keyed by the result-relevant options and by the code of both experiment folders."""
    relevant = {k: v for k, v in sorted(ctx.options.items()) if k not in {"n_jobs"}}
    if "code" not in _CELL_KEYS:
        files = sorted(HERE.glob("*.py")) + sorted((NEW / "experiments").glob("*.py"))
        _CELL_KEYS["code"] = {f.relative_to(REPO).as_posix(): common.text_sha256(f) for f in files}
    payload = dict(options=relevant, code=_CELL_KEYS["code"])
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True, default=str).encode()).hexdigest()[:12]
    root = ctx.work / "cells" / f"run_{digest}"
    if not (root / "key.json").exists():
        common.write_json(root / "key.json", payload)
    return root


def cell_tables(ctx, cell_key, tables=None):
    """Persist (or restore) one model x split cell's tables so finished cells survive restarts."""
    root = cells_root(ctx)
    marker = root / f"{cell_key}.done.json"
    if tables is not None:
        for name, table in tables.items():
            common.write_csv(root / cell_key / name, table)
        common.write_json(marker, dict(completed_utc=common.utc(), tables=sorted(tables)))
        return tables
    if not marker.exists():
        return None
    out = {}
    for name in common.read_json(marker).get("tables", []):
        try:
            out[name] = pd.read_csv(root / cell_key / name)
        except pd.errors.EmptyDataError:
            out[name] = pd.DataFrame()
    return out
