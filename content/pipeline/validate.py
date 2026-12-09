"""Validate level files: JSON schema plus cross-reference checks.

    python validate.py ../../app/assets/content/a1.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from common import EXPLAIN_LANGS, SCHEMA_PATH


def validate_level(data: dict) -> list[str]:
    errors: list[str] = []
    try:
        import jsonschema
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        v = jsonschema.Draft202012Validator(schema)
        errors += [f"{'/'.join(map(str, e.path))}: {e.message}" for e in v.iter_errors(data)]
    except ImportError:
        print("  note: jsonschema not installed, running reference checks only")

    ids: dict[str, set[str]] = {k: {r["id"] for r in data.get(k, [])}
                                for k in ("units", "lessons", "vocab", "sentences", "grammar", "texts")}
    all_ids = [r["id"] for k in ids for r in data.get(k, [])]
    dupes = {i for i in all_ids if all_ids.count(i) > 1}
    errors += [f"duplicate id {d}" for d in sorted(dupes)]

    for u in data.get("units", []):
        errors += [f"{u['id']}: unknown lesson {l}" for l in u["lessonIds"] if l not in ids["lessons"]]
    for l in data.get("lessons", []):
        if l["unitId"] not in ids["units"]:
            errors.append(f"{l['id']}: unknown unit {l['unitId']}")
        pool = ids["sentences"] if l["type"] == "listening" else ids["vocab"]
        errors += [f"{l['id']}: unknown item {i}" for i in l.get("items", []) if i not in pool]
        if l["type"] == "grammar" and l.get("grammarId") not in ids["grammar"]:
            errors.append(f"{l['id']}: unknown grammar {l.get('grammarId')}")
        if l["type"] == "reading" and l.get("textId") not in ids["texts"]:
            errors.append(f"{l['id']}: unknown text {l.get('textId')}")
    for w in data.get("vocab", []):
        errors += [f"{w['id']}: unknown sentence {s}" for s in w.get("sentenceIds", []) if s not in ids["sentences"]]
        missing = [lang for lang in EXPLAIN_LANGS if not w["translations"].get(lang)]
        if missing and not w.get("needsReview"):
            errors.append(f"{w['id']}: missing translations {missing}")
    for t in data.get("texts", []):
        errors += [f"{t['id']}: unknown glossary word {g}" for g in t.get("glossary", []) if g not in ids["vocab"]]

    # A vocabulary row carries the theme it belongs to; it must sit in the unit
    # whose theme that is, or a unit ends up teaching another unit's words.
    unit_of_vocab: dict[str, str] = {}
    for l in data.get("lessons", []):
        for i in l.get("items", []):
            unit_of_vocab.setdefault(i, l["unitId"])
    unit_order = {u["id"]: u["order"] for u in data.get("units", [])}
    for w in data.get("vocab", []):
        th = w.get("theme")
        u = unit_of_vocab.get(w["id"])
        if th is None or u is None:
            continue
        if unit_order.get(u) != th:
            errors.append(f"{w['id']}: theme {th} filed under unit {u} (order {unit_order.get(u)})")

    # Practice items and the fields the printed book reads.
    ex = {e["id"]: e for e in data.get("exercises", [])}
    if len(ex) != len(data.get("exercises", [])):
        errors.append("duplicate exercise id")
    for e in data.get("exercises", []):
        if e["lessonId"] not in ids["lessons"]:
            errors.append(f"{e['id']}: unknown lesson {e['lessonId']}")
        if not str(e.get("answer", "")).strip():
            errors.append(f"{e['id']}: empty answer")
    for l in data.get("lessons", []):
        errors += [f"{l['id']}: unknown exercise {i}" for i in l.get("exerciseIds", []) if i not in ex]
        errors += [f"{l['id']}: exercise {i} belongs to another lesson" for i in l.get("exerciseIds", [])
                   if i in ex and ex[i]["lessonId"] != l["id"]]
    for u in data.get("units", []):
        errors += [f"{u['id']}: unknown exercise {i}" for i in u.get("exerciseIds", []) if i not in ex]
        earlier = {x["id"] for x in data.get("units", []) if x["order"] < u["order"]}
        errors += [f"{u['id']}: recycleFrom is not an earlier unit {i}" for i in u.get("recycleFrom", [])
                   if i not in earlier]
    audio = [a for k in ("vocab", "sentences", "texts") for r in data.get(k, []) for a in [r.get("audioId")] if a]
    dup_audio = {a for a in audio if audio.count(a) > 1}
    errors += [f"duplicate audioId {a}" for a in sorted(dup_audio)]
    if not data.get("level", {}).get("book"):
        errors.append("level.book: missing edition metadata the book prints")
    return errors


def main() -> None:
    bad = 0
    for arg in sys.argv[1:]:
        data = json.loads(Path(arg).read_text(encoding="utf-8"))
        errors = validate_level(data)
        print(f"{arg}: {'OK' if not errors else f'{len(errors)} errors'}")
        for e in errors[:50]:
            print("  -", e)
        bad += bool(errors)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
