#!/usr/bin/env python3
"""Skill 3 — Hệ thống 06 KPI & Đối chiếu Độc lập SQLite 3 (Owner: Hà Thuỳ Dương — B25DTQT115)"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from server_agent_nhom7 import load_dimensions, run_skill_data_prep, run_skill_eda_and_hypothesis, compute_kpi_slice, run_independent_sqlite_crosscheck, run_skill_kpi  # noqa: E402

if __name__ == "__main__":
    dims = load_dimensions()
    tx = [(fn, (ROOT / "du_lieu_goc" / fn).read_text(encoding="utf-8-sig")) for fn in ("source_A.csv", "source_B.csv")]
    s1 = run_skill_data_prep(tx, dims, [])
    eda_h = run_skill_eda_and_hypothesis(s1["clean_rows"])
    fy = compute_kpi_slice(s1["clean_rows"], dims["targets"])
    sq = run_independent_sqlite_crosscheck(s1["clean_rows"], dims["targets"], fy)
    res = run_skill_kpi(s1["clean_rows"], dims["targets"], sq, eda_h["eda"]["correlations"]["discount_vs_gm_spearman_rho"])
    print(json.dumps({"fy": res["fy"], "sqlite_all_pass": res["sqlite_all_pass"]}, ensure_ascii=False, indent=2))
