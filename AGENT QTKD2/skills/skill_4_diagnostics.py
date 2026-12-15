#!/usr/bin/env python3
"""Skill 4 — Phân rã Đóng góp Q3–Q4, Kiểm định Giả thuyết, 03 Insights & 02 Hành động (Owner: Hoàng Kim Huệ)"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from server_agent_nhom7 import load_dimensions, run_skill_data_prep, run_skill_eda_and_hypothesis, compute_kpi_slice, run_independent_sqlite_crosscheck, run_skill_kpi, run_skill_diagnostics, run_skill_insights  # noqa: E402

if __name__ == "__main__":
    dims = load_dimensions()
    tx = [(fn, (ROOT / "du_lieu_goc" / fn).read_text(encoding="utf-8-sig")) for fn in ("source_A.csv", "source_B.csv")]
    s1 = run_skill_data_prep(tx, dims, [])
    eda_h = run_skill_eda_and_hypothesis(s1["clean_rows"])
    fy = compute_kpi_slice(s1["clean_rows"], dims["targets"])
    sq = run_independent_sqlite_crosscheck(s1["clean_rows"], dims["targets"], fy)
    kpi = run_skill_kpi(s1["clean_rows"], dims["targets"], sq, eda_h["eda"]["correlations"]["discount_vs_gm_spearman_rho"])
    diag = run_skill_diagnostics(s1["clean_rows"], kpi)
    ins = run_skill_insights(eda_h["eda"], kpi, diag, eda_h["hypothesis_tests"])
    print(json.dumps({"additive_pass": diag["additive_pass"], "actions": ins["actions_2_structured"]}, ensure_ascii=False, indent=2))
