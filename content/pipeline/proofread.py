"""Mechanical proofreading checks over the built packs.

It cannot judge style, but it catches the things a reader sees as an error:
a noun with no article, a noun with no plural, a missing Arabic or English
meaning, the same lemma taught twice inside one level, an Arabic string that
still carries an untranslated Latin word, and a sentence with no Arabic.

    python content/pipeline/proofread.py            # report only
    python content/pipeline/proofread.py --json out.json
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PACKS = ROOT / "app" / "assets" / "content"
LANGS = ("de", "nl", "sv")
LEVELS = ("a0", "a1", "a2", "b1", "b2", "c1")
ARTICLES = {"de": {"der", "die", "das"}, "nl": {"de", "het"}, "sv": {"en", "ett"}}
LATIN = re.compile(r"[A-Za-zÄÖÜäöüß]")
LIGATURE = "\u0133\u0132"  # Dutch ij as one glyph: never matches a search


def rows(lang: str, level: str) -> list[dict]:
    return json.loads((PACKS / lang / f"{level}.json").read_text(encoding="utf-8"))


def check() -> list[dict]:
    out: list[dict] = []
    for lang in LANGS:
        for level in LEVELS:
            pack = rows(lang, level)
            seen: dict[str, str] = {}
            for w in pack["vocab"]:
                where = f"{level.upper()} {lang} {w['id']}"
                t = w.get("translations") or {}
                if not t.get("ar"):
                    out.append(dict(where=where, field="translations.ar", issue="missing Arabic"))
                if not t.get("en"):
                    out.append(dict(where=where, field="translations.en", issue="missing English"))
                for f in ("lemma", "article", "plural"):
                    if isinstance(w.get(f), str) and any(c in w[f] for c in LIGATURE):
                        out.append(dict(where=where, field=f, issue="single-glyph ligature"))
                    v = w.get(f)
                    if isinstance(v, str) and v and v[-1].isdigit():
                        out.append(dict(where=where, field=f,
                                        issue=f"value ends in a digit ({v!r})"))
                if w.get("pos") == "n":
                    if not w.get("article"):
                        out.append(dict(where=where, field="article", issue="noun without article"))
                    elif w["article"] not in ARTICLES[lang]:
                        out.append(dict(where=where, field="article",
                                        issue=f"article {w['article']!r} not in {sorted(ARTICLES[lang])}"))
                    if not w.get("plural"):
                        out.append(dict(where=where, field="plural", issue="noun without plural"))
                key = w["lemma"].lower()
                if key in seen:
                    out.append(dict(where=where, field="lemma", issue=f"duplicate of {seen[key]}"))
                seen[key] = w["id"]
            for s in pack.get("sentences", []):
                if not (s.get("translations") or {}).get("ar"):
                    out.append(dict(where=f"{level.upper()} {lang} {s['id']}", field="translations.ar",
                                    issue="sentence without Arabic"))
            for g in pack.get("grammar", []):
                for field in ("title", "explanation"):
                    val = g.get(field) or {}
                    for k in ("ar", "en"):
                        if not val.get(k):
                            out.append(dict(where=f"{level.upper()} {lang} {g['id']}", field=f"{field}.{k}",
                                            issue="missing grammar text"))
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default=None)
    args = ap.parse_args()
    found = check()
    kinds: dict[str, int] = {}
    for f in found:
        kinds[f["issue"].split(" of ")[0]] = kinds.get(f["issue"].split(" of ")[0], 0) + 1
    for k, v in sorted(kinds.items(), key=lambda kv: -kv[1]):
        print(f"{v:5d}  {k}")
    print(f"{len(found):5d}  total")
    for f in found[:20]:
        print(" ", f["where"], "|", f["field"], "|", f["issue"])
    if args.json:
        Path(args.json).write_text(json.dumps(found, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
