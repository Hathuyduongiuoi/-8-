#!/usr/bin/env python3
"""Skill 1 — Chuẩn bị, Làm sạch, Cách ly & Hợp nhất Dữ liệu (Owner: Lê Thị Quỳnh Anh)"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from server_agent_nhom7 import load_dimensions, run_skill_data_prep  # noqa: E402

if __name__ == "__main__":
    dims = load_dimensions()
    logs = []
    tx = [(fn, (ROOT / "du_lieu_goc" / fn).read_text(encoding="utf-8-sig")) for fn in ("source_A.csv", "source_B.csv")]
    res = run_skill_data_prep(tx, dims, logs)
    print(json.dumps(res["reconciliation"], ensure_ascii=False, indent=2))
