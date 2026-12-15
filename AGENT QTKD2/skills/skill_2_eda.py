#!/usr/bin/env python3
"""Skill 2 — Khám phá Dữ liệu (EDA), Tương quan, Ngoại lai & Giả thuyết H1–H2 (Owner: Trần Gia Bảo)"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from server_agent_nhom7 import load_dimensions, run_skill_data_prep, run_skill_eda_and_hypothesis  # noqa: E402

if __name__ == "__main__":
    dims = load_dimensions()
    tx = [(fn, (ROOT / "du_lieu_goc" / fn).read_text(encoding="utf-8-sig")) for fn in ("source_A.csv", "source_B.csv")]
    s1 = run_skill_data_prep(tx, dims, [])
    res = run_skill_eda_and_hypothesis(s1["clean_rows"])
    print(json.dumps({"completed_n": res["eda"]["completed_n"], "mean": res["eda"]["mean_revenue"], "median": res["eda"]["median_revenue"], "correlations": res["eda"]["correlations"]}, ensure_ascii=False, indent=2))
