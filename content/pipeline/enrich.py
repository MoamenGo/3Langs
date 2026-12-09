"""Add the fields the printed book and the audio track list need.

Every pack is enriched after it is built, so the app and the book read the same
file and nothing is authored twice:

* `level.book`: edition metadata the imprint, colophon and cover print.
* `audioId` on every sentence, vocabulary entry and text.
* `exercises`: grammar exercises promoted out of `grammar.exercises` plus
  cloze items generated from the unit's own sentences, each with its answer
  and the lesson it belongs to, so the book can print a practice page and an
  answer key without a second source of truth.
* `unit.exerciseIds` and `lesson.exerciseIds`.
* `unit.recycleFrom`: the earlier units a unit's review draws on.
* `texts[].wordCount`.

The pass is idempotent: running it twice changes nothing.

    python content/pipeline/enrich.py app/assets/content/de/a1.json
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

BOOK = {
    "imprint": "3Lang",
    "edition": "الطبعة الأولى 2026",
    "isbn": None,
    "trim": "176x250",
    "bleedMm": 3,
    "paper": "ورق داخلي 90 جم غير مطلي",
    "cover": "غلاف 300 جم",
    "audioBaseUrl": None,
    "license": "CC BY-SA 4.0",
}
SRC, LIC = "3lang-original", "CC BY-SA 4.0"
WORD_CH = "0-9A-Za-z\\u00C0-\\u024F\\u1E00-\\u1EFF"
RECYCLE_DEPTH = 3


def _word_re(lemma: str) -> re.Pattern:
    return re.compile(rf"(?<![{WORD_CH}]){re.escape(lemma)}(?![{WORD_CH}])", re.IGNORECASE)


def _suffix_re(lemma: str, extra: int = 3) -> re.Pattern:
    """Match a citation form plus a short inflectional ending.

    Swedish (and to a lesser degree Dutch) inflect inside the word: the pack
    stores `gryta` while the sentence says `grytan`, so an exact-form match
    leaves those sentences without a cloze item."""
    return re.compile(rf"(?<![{WORD_CH}]){re.escape(lemma)}[a-z\u00C0-\u024F]{{1,{extra}}}(?![{WORD_CH}])",
                      re.IGNORECASE)


def cloze_items(words: list[dict], sentences: list[dict], limit: int = 10,
                lang: str = "de") -> list[tuple[str, str, str]]:
    """Blank a unit word inside the unit's own sentences; the answer is the form
    that was in the sentence, so the key cannot disagree with the text."""
    out: list[tuple[str, str, str]] = []
    seen: set[str] = set()
    for s in sentences:
        text = s["text"]
        for w in words:
            lemma = w["lemma"]
            if len(lemma) < 3:
                continue
            m = _word_re(lemma).search(text)
            if not m and lang in ("sv", "nl") and len(lemma) >= 4:
                m = _suffix_re(lemma).search(text)
            if not m:
                continue
            surface = text[m.start():m.end()]
            prompt = f"{text[:m.start()]}____{text[m.end():]}"
            if prompt in seen:
                break
            seen.add(prompt)
            out.append((prompt, surface, lemma))
            break
        if len(out) >= limit:
            break
    return out



ASK_WORD = {"de": "Schreibe das deutsche Wort für: ", "nl": "Schrijf het Nederlandse woord voor: ",
            "sv": "Skriv det svenska ordet för: "}


def exam_items(pack: dict, unit: dict, lesson: dict) -> list[dict]:
    """Thirty mock-exam items for the level: reading, grammar and vocabulary.

    Every prompt comes from the level's own content, in the level's language,
    so the exam cannot drift away from what the units taught.
    """
    lang = pack.get("lang", "de")
    level = pack.get("level", "B2")
    items: list[tuple[str, str, str, str]] = []
    for t in pack.get("texts", [])[:5]:
        for q in (t.get("questions") or [])[:1]:
            opts = q.get("options") or []
            idx = q.get("answer")
            if isinstance(idx, int) and 0 <= idx < len(opts):
                items.append(("fill_blank", f'{t["title"]}: {q["question"]}', opts[idx], ""))
    grammar = [g for g in pack.get("grammar", []) if g.get("exercises")]
    step = max(1, len(grammar) * 2 // 13) if grammar else 1
    picked = grammar[::step][:13]
    for g in picked:
        for ex in g["exercises"][:1]:
            items.append((ex.get("type", "fill_blank"), ex["prompt"], ex["answer"], ex.get("base", "")))
    words = [w for w in pack.get("vocab", []) if w.get("translations", {}).get("ar")]
    n_need = 30 - len(items)
    if words and n_need > 0:
        step_w = max(1, len(words) // n_need)
        for w in words[::step_w][:n_need]:
            items.append(("fill_blank", ASK_WORD[lang] + w["translations"]["ar"], w["lemma"], ""))
    out = []
    for n, (typ, prompt, answer, base) in enumerate(items[:30], start=1):
        out.append({"id": f'{unit["id"]}.exam.{n:02d}', "lessonId": lesson["id"], "unitId": unit["id"],
                    "type": typ, "prompt": prompt, "answer": answer, "base": base,
                    "source": SRC, "license": LIC})
    return out

def enrich(pack: dict) -> dict:
    lvl = pack.setdefault("level", {})
    lvl["book"] = {**BOOK, **(lvl.get("book") or {})}

    for s in pack.get("sentences", []):
        s.setdefault("audioId", f'{s["id"]}.audio')
    for w in pack.get("vocab", []):
        w.setdefault("audioId", f'{w["id"]}.audio')
    for t in pack.get("texts", []):
        t.setdefault("audioId", f'{t["id"]}.audio')
        if t.get("body") and not t.get("wordCount"):
            t["wordCount"] = len(t["body"].split())

    vocab_by_id = {w["id"]: w for w in pack.get("vocab", [])}
    sent_by_id = {s["id"]: s for s in pack.get("sentences", [])}
    lessons_by_unit: dict[str, list[dict]] = {}
    for l in pack.get("lessons", []):
        lessons_by_unit.setdefault(l["unitId"], []).append(l)

    exercises: list[dict] = []
    for unit in pack.get("units", []):
        unit_ex: list[str] = []
        for lesson in sorted(lessons_by_unit.get(unit["id"], []), key=lambda l: l["order"]):
            if lesson["type"] == "grammar":
                g = next((g for g in pack.get("grammar", []) if g["id"] == lesson.get("grammarId")), None)
                if not g:
                    continue
                ids = []
                for n, ex in enumerate(g.get("exercises", []), start=1):
                    eid = f'{g["id"]}.ex{n:02d}'
                    exercises.append({"id": eid, "lessonId": lesson["id"], "unitId": unit["id"],
                                      "type": ex.get("type", "fill_blank"), "prompt": ex["prompt"],
                                      "answer": ex["answer"], "base": ex.get("base"),
                                      "source": SRC, "license": LIC})
                    ids.append(eid)
                lesson["exerciseIds"] = ids
                unit_ex += ids
            if lesson["type"] == "exam":
                records = exam_items(pack, unit, lesson)
                exercises.extend(records)
                ids = [r["id"] for r in records]
                lesson["exerciseIds"] = ids
                unit_ex += ids
        words = [vocab_by_id[i] for l in lessons_by_unit.get(unit["id"], [])
                 if l["type"] in ("vocab", "review") for i in l.get("items", []) if i in vocab_by_id]
        sents = [sent_by_id[i] for l in lessons_by_unit.get(unit["id"], [])
                 if l["type"] == "listening" for i in l.get("items", []) if i in sent_by_id]
        unit_lessons = sorted(lessons_by_unit.get(unit["id"], []), key=lambda l: l["order"])
        anchor = next((l["id"] for l in unit_lessons if l["type"] == "review"),
                      unit_lessons[-1]["id"] if unit_lessons else None)
        for n, (prompt, answer, base) in enumerate(cloze_items(words, sents, lang=pack.get("lang", "de")), start=1):
            if not anchor:
                break
            eid = f'{unit["id"]}.cloze.{n:02d}'
            exercises.append({"id": eid, "lessonId": anchor, "unitId": unit["id"],
                              "type": "cloze", "prompt": prompt, "answer": answer, "base": base,
                              "source": SRC, "license": LIC})
            unit_ex.append(eid)
        unit["exerciseIds"] = unit_ex

    ordered = sorted(pack.get("units", []), key=lambda u: u["order"])
    for i, unit in enumerate(ordered):
        prev = [u["id"] for u in ordered[max(0, i - RECYCLE_DEPTH):i]]
        unit["recycleFrom"] = prev

    if exercises:
        pack["exercises"] = exercises
    return pack


def main() -> None:
    for arg in sys.argv[1:]:
        path = Path(arg)
        pack = json.loads(path.read_text(encoding="utf-8"))
        before = len(pack.get("exercises", []))
        pack = enrich(pack)
        path.write_text(json.dumps(pack, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{arg}: {before} -> {len(pack.get('exercises', []))} exercises")


if __name__ == "__main__":
    main()
