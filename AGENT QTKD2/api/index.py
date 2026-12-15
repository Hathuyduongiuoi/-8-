#!/usr/bin/env python3
"""Vercel Zero-Config Python Serverless Entrypoint (`/api` & `/api/index`) for Web AI Agent Nhóm 7."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from server_agent_nhom7 import AgentHandler, main  # noqa: E402


class handler(AgentHandler):
    """Native Vercel `@vercel/python` BaseHTTPRequestHandler."""

    pass


if __name__ == "__main__":
    main()
