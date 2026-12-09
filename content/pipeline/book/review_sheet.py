"""One review sheet per unit: every word with its article, plural and the Dutch
and Swedish equivalents, for the author to check the forms before print.

    python content/pipeline/book/review_sheet.py --level A1
    python content/pipeline/book/review_sheet.py --level A1 --lang de --out DIR

Writes <out>/<lang>-<level>-u<NN>-review.md, one file per unit, plus a CSV per
level for spreadsheet review. The same file names every time, so a re-run
replaces them instead of piling up.
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT = ROOT / "app" / "assets" / "content"
LANGS = ("de", "nl", "sv")
LANG_NAME = {"de": "German", "nl": "Dutch", "sv": "Swedish"}


def form(w: dict) -> str:
    return ((w.get("article") + " ") if w.get("article") else "") + w["lemma"]


def load(lang: str, level: str) -> dict:
    return json.loads((CONTENT / lang / f"{level.lower()}.json").read_text(encoding="utf-8"))


def sheets(lang: str, level: str, out: Path) -> list[Path]:
    pack = load(lang, level)
    others = {l: load(l, level) for l in LANGS}
    by_concept: dict[str, dict[str, dict]] = {}
    for l, p in others.items():
        for w in p["vocab"]:
            if w.get("conceptId"):
                by_concept.setdefault(w["conceptId"], {})[l] = w
    vocab = {w["id"]: w for w in pack["vocab"]}
    lessons = {}
    for l in pack["lessons"]:
        lessons.setdefault(l["unitId"], []).append(l)
    written = []
    rows_all = []
    for unit in sorted(pack["units"], key=lambda u: u["order"]):
        ids = [i for l in sorted(lessons.get(unit["id"], []), key=lambda l: l["order"])
               if l["type"] == "vocab" for i in l["items"]]
        if not ids:
            continue
        rows = []
        for i in ids:
            w = vocab[i]
            sib = by_concept.get(w.get("conceptId"), {})
            rows.append({
                "concept": (w.get("conceptId") or "").rsplit(".", 1)[-1],
                "pos": w["pos"],
                "article": w.get("article") or "",
                "lemma": w["lemma"],
                "plural": w.get("plural") or "",
                "ar": w["translations"].get("ar", ""),
                "en": w["translations"].get("en", ""),
                "nl": form(sib["nl"]) if "nl" in sib else "",
                "sv": form(sib["sv"]) if "sv" in sib else "",
                "de": form(sib["de"]) if "de" in sib else "",
            })
        rows_all += [{"unit": unit["order"], **r} for r in rows]
        lines = [f"# {LANG_NAME[lang]} {level} · unit {unit['order']} · {unit['theme']['en']}",
                 "",
                 f"{len(rows)} words. Check the article, the plural and the two sister forms.",
                 "",
                 "| # | concept | pos | article | word | plural | Arabic | English | Dutch | Swedish |",
                 "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
        for n, r in enumerate(rows, 1):
            lines.append(f"| {n} | {r['concept']} | {r['pos']} | {r['article']} | {r['lemma']} | "
                         f"{r['plural']} | {r['ar']} | {r['en']} | {r['nl']} | {r['sv']} |")
        target = out / f"{lang}-{level.lower()}-u{unit['order']:02d}-review.md"
        target.write_text("\n".join(lines) + "\n", encoding="utf-8")
        written.append(target)
    csv_target = out / f"{lang}-{level.lower()}-review.csv"
    with csv_target.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["unit", "concept", "pos", "article", "lemma",
                                                "plural", "ar", "en", "nl", "sv", "de"])
        writer.writeheader()
        writer.writerows(rows_all)
    written.append(csv_target)
    return written


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", choices=LANGS, action="append")
    ap.add_argument("--level", default="A1")
    ap.add_argument("--out", default=str(Path(__file__).resolve().parent / "review"))
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for lang in args.lang or LANGS:
        for path in sheets(lang, args.level, out):
            print(path)


if __name__ == "__main__":
    main()
