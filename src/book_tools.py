#!/usr/bin/env python3
# /// script
# dependencies = [
#   "pymupdf",
#   "pymupdf4llm",
# ]
# ///
"""Wrapper tiện lợi trỏ tới CLI chính thức tại .agents/skills/book-translation/scripts/book_pipeline.py."""

from __future__ import annotations

import runpy
from pathlib import Path

SKILL_SCRIPT = (
    Path(__file__).resolve().parent.parent
    / ".agents"
    / "skills"
    / "book-translation"
    / "scripts"
    / "book_pipeline.py"
)

if __name__ == "__main__":
    runpy.run_path(str(SKILL_SCRIPT), run_name="__main__")
