"""Report which level owns how many words, and whether any level is starved.

A word belongs to the lowest level that needs it. build_levels.skipped_concepts
drops a row when any of the three languages already teaches it, so a word that
appears in two levels lands in the earlier one and the later level loses it. If
enough rows collide, a later level falls under the app's floor of 100 words and
the app test fails.

Run this before and after adding vocabulary to a level:

    python3 content/pipeline/check_ownership.py

Exit code 1 means a level is under its floor and the build should not ship.
"""
from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
APP_CONTENT = ROOT / "app" / "assets" / "content"
LEVELS = ["a0", "a1", "a2", "b1", "b2", "c1"]
FLOOR = 100  # app/test/content_test.dart: every level but A0 needs 100 words
# Per-level new words. A1 and A2 follow the CEFR vocabulary lists (Goethe's
# Wortliste: about 650 words for A1 and 1300 cumulative for A2, so roughly 650
# new words per level); B2 and C1 targets are the project's own and provisional.
TARGETS = {"a0": 50, "a1": 650, "a2": 670, "b1": 900, "b2": 900, "c1": 900}


def intended(level: str) -> int:
    """How many word rows the level's source asks for, before dedupe."""
    if level in ("a0", "a1"):
        return 0  # written by starter_v2.py and merged, not a flat row list
    data = importlib.import_module(f"levels.{level}")
    return sum(len([r for r in u["words"].strip().splitlines() if r.strip()]) for u in data.UNITS)


def main() -> int:
    sys.path.insert(0, str(ROOT / "content" / "data"))
    print(f"{'level':6}{'words':>8}{'target':>8}{'floor':>7}{'texts':>7}  note")
    starved = []
    for lv in LEVELS:
        counts, texts = {}, 0
        for lang in ("de", "nl", "sv"):
            p = json.loads((APP_CONTENT / lang / f"{lv}.json").read_text(encoding="utf-8"))
            counts[lang] = len(p["vocab"])
            texts = len(p["texts"])
        n = min(counts.values())
        target = TARGETS[lv]
        note = []
        if n < FLOOR and lv != "a0":
            note.append("UNDER THE APP FLOOR")
            starved.append(lv)
        if lv != "a0" and n < target:
            note.append(f"{target - n} short of target")
        if len(set(counts.values())) > 1:
            note.append("languages disagree: " + ", ".join(f"{k} {v}" for k, v in counts.items()))
        print(f"{lv:6}{n:>8}{target:>8}{FLOOR:>7}{texts:>7}  {'; '.join(note)}")
    if starved:
        print(f"\nstarved: {', '.join(starved)} - add words there before adding them anywhere below")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
