"""Build the course packs after the starter: A1 units 5-12, then A2, B1, B2
and C1, for German, Dutch and Swedish (phases 4 and 5).

    python content/pipeline/starter_v2.py          # A0 + A1 units 1-4 first
    python content/pipeline/build_levels.py        # all languages, all levels
    python content/pipeline/build_levels.py --lang nl --level B1

The hand-written data is in content/data/levels/{a1,a2,b1,b2,c1}.py: one
shared table per unit (a concept per row, with the word in all three
languages and its Arabic and English meaning), example sentences in all three
languages, and a grammar point per language. Each unit becomes five lessons:
two vocabulary lessons, grammar, listening (dictation of the unit's
sentences) and a unit review. The last unit of each level is its review and
mock exam; passing the exam moves the learner to the next level.
"""
from __future__ import annotations

import argparse
import importlib
import json
import sys
from pathlib import Path

from common import APP_CONTENT_DIR, slug

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "content" / "data"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import starter_v2  # noqa: E402
from levels import a1_topup, c1_texts, c1_topup  # noqa: E402
import enrich as enrich_mod  # noqa: E402

LANGS = ("de", "nl", "sv")
LEVELS = ("A1", "A2", "B1", "B2", "C1")
VERSION = "2026.12.09-book-fields"
LISTENING_MAX = 10  # dictation items per listening lesson; the unit's other sentences still exist
SRC, LIC = "3lang-original", "CC BY-SA 4.0"
OUTLINE = json.loads((ROOT / "content" / "outline" / "course_outline.json").read_text(encoding="utf-8"))
ARTICLES = {"de": {"der", "die", "das"}, "nl": {"de", "het"}, "sv": {"en", "ett"}}
POS = {"n": "noun", "v": "verb", "adj": "adjective", "adv": "adverb", "phr": "phrase",
       "prep": "preposition", "conj": "conjunction", "pron": "pronoun", "num": "numeral",
       "int": "interjection"}
LANG_COL = {"de": 0, "nl": 1, "sv": 2}
NAMES = {"de": ("German", "الألماني"), "nl": ("Dutch", "الهولندي"), "sv": ("Swedish", "السويدي")}


def parse_word(cell: str, lang: str):
    """'der Bahnhof, Bahnhöfe' -> ('Bahnhof', 'der', 'Bahnhöfe')."""
    cell = cell.strip()
    plural = None
    if "," in cell:
        cell, plural = (x.strip() for x in cell.split(",", 1))
        plural = plural or None
    parts = cell.split(" ", 1)
    if len(parts) == 2 and parts[0] in ARTICLES[lang]:
        return parts[1], parts[0], plural
    return cell, None, plural


def rows(block: str, n: int) -> list[list[str]]:
    out = []
    for line in block.strip().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        cells = [c.strip() for c in line.split("|")]
        if len(cells) != n:
            raise ValueError(f"expected {n} cells, got {len(cells)}: {line}")
        out.append(cells)
    return out


def outline_level(level: str) -> dict:
    return next(l for l in OUTLINE["levels"] if l["id"] == level)


def parse_display(cell: str, lang: str) -> str:
    lemma, article, _ = parse_word(cell, lang)
    return f"{article} {lemma}" if article else lemma


def skipped_concepts(level: str, data) -> set[str]:
    """Rows whose word, in any of the three languages, is already taught in a
    lower level (or A1 units 1-4) or earlier in this level. Skipping the whole
    row keeps the three courses teaching the same concepts."""
    order = ["A0", "A1", "A2", "B1", "B2", "C1"]
    seen = {l: set() for l in LANGS}
    for lang in LANGS:
        for lv in order[: order.index(level) + 1]:
            f = APP_CONTENT_DIR / lang / f"{lv.lower()}.json"
            if not f.exists() or (lv == level and level != "A1"):
                continue
            for v in json.loads(f.read_text(encoding="utf-8"))["vocab"]:
                seen[lang].add(f"{v['article']} {v['lemma']}" if v.get("article") else v["lemma"])
    skip = set()
    for u in data.UNITS:
        for r in rows(u["words"], 7):
            disp = {l: parse_display(r[4 + LANG_COL[l]], l) for l in LANGS}
            dup = [l for l in LANGS if disp[l] in seen[l]]
            if dup:
                print(f"  skip {level} {u['key']} {r[0]}: already taught in {', '.join(dup)}")
                skip.add(r[0])
                continue
            for l in LANGS:
                seen[l].add(disp[l])
    return skip


def build_text(lang: str, level: str, key: str, spec: dict, unit_vocab: list[dict]):
    """One reading text for a unit, in this language, with English and Arabic."""
    tid = f"{lang}.{level.lower()}.text.{spec.get('slug', key)}"
    by_concept = {v["conceptId"].rsplit(".", 1)[-1]: v["id"] for v in unit_vocab}
    glossary = [by_concept[c] for c in spec.get("glossary", []) if c in by_concept]
    record = {
        "id": tid, "level": level, "kind": "reading",
        "title": spec["title"][lang], "body": spec["body"][lang],
        "translation": {"en": spec["en"], "ar": spec["ar"]},
        "glossary": glossary,
        # Authors write the correct option as text; the app stores its index.
        "questions": [{"question": q, "options": list(opts),
                       "answer": (list(opts).index(ans) if isinstance(ans, str) and ans in opts else ans)}
                      for q, opts, ans in spec["questions"][lang]],
        "source": SRC, "license": LIC,
    }
    return tid, record


TEXT_BY_UNIT = {}


def build_units(lang: str, level: str, data, taken: set, start_order: int, skip: set):
    """Units, lessons, vocab, sentences, grammar and writing for one level."""
    lv = level.lower()
    p = f"{lang}.{lv}."
    col = LANG_COL[lang]
    out = {k: [] for k in ("units", "lessons", "vocab", "sentences", "grammar", "texts", "writingPrompts")}
    THEME_OF = getattr(data, "THEME_OF", {})
    oul = outline_level(level)
    en_name, ar_name = NAMES[lang]
    # Units carry their own display position ("pos") and theme, so the book and
    # the app can show a different order without renaming ids: lesson and unit
    # ids are what an installed app keys lesson progress on.
    for u in sorted(data.UNITS, key=lambda x: x.get("pos", int(x["key"][1:]))):
        key = u["key"]
        key_order = int(key[1:])
        order = u.get("pos", key_order)
        if order < start_order:
            continue
        shared = next(x for x in oul["units"] if x["order"] == key_order)
        theme = shared["theme"]
        uid = f"{p}{key}"
        # C1 carries extra rows and sentences in c1_topup.py. A top-up row is
        # dropped when the level already teaches that word: two cards for one
        # lemma in the same level is the duplicate the proofread pass flags.
        extra_w = c1_topup.TOPUP.get(key, "") if level == "C1" else ""
        extra_s = c1_topup.SENTENCES.get(key, "") if level == "C1" else ""
        if extra_w:
            # Drop a top-up row when any of the three languages already teaches
            # that word, the same rule skipped_concepts applies across levels,
            # so the three courses keep teaching the same concepts in step.
            have = set()
            for other in data.UNITS:
                for r in rows(other["words"], 7):
                    for i in range(3):
                        have.add(parse_word(r[4 + i], LANGS[i])[0].lower())

            def fresh(row: str) -> bool:
                cells = [c.strip() for c in row.split("|")]
                if len(cells) < 7:
                    return False
                return not any(parse_word(cells[4 + i], LANGS[i])[0].lower() in have
                               for i in range(3))

            extra_w = "\n".join(r for r in extra_w.splitlines() if r.strip() and fresh(r))
        # Sentences.
        sent_ids = []
        for i, (en, ar, *forms) in enumerate(rows(u["sentences"] + extra_s, 5), start=1):
            sid = f"{p}sent.{key}_{i:02d}"
            out["sentences"].append({
                "id": sid, "text": forms[col], "translations": {"ar": ar, "en": en},
                "source": SRC, "license": LIC, "needsReview": False,
            })
            sent_ids.append(sid)
        # Words.
        word_ids = []
        unit_vocab = []
        for concept, pos, en, ar, *forms in [r for r in rows(u["words"] + extra_w, 7) if r[0] not in skip]:
            lemma, article, plural = parse_word(forms[col], lang)
            e = starter_v2.vocab_entry(lang, level, lemma, article, plural, POS.get(pos, pos),
                                       en, ar, concept, taken)
            # The theme a row belongs to, so validate.py can fail a row filed
            # under a unit whose theme it does not match.
            e["theme"] = THEME_OF.get(concept, order)
            unit_vocab.append(e)
            word_ids.append(e["id"])
        starter_v2.link_sentences(lang, unit_vocab, out["sentences"][-len(sent_ids):])
        out["vocab"].extend(unit_vocab)
        # Grammar.
        g = u["grammar"][lang]
        gid = f"{p}gram.{key}"
        out["grammar"].append({
            "id": gid, "level": level,
            "title": {"en": g["title"][0], "ar": g["title"][1]},
            "explanation": {"en": g["text"][0], "ar": g["text"][1]},
            "table": {"headers": g["table"][0], "rows": g["table"][1:]} if g.get("table") else None,
            "exampleSentenceIds": sent_ids[:2],
            "exercises": [{"type": "fill_blank", "prompt": pr, "answer": a, "base": b}
                          for pr, a, b in g["exercises"]],
            "source": SRC, "license": LIC,
        })
        if out["grammar"][-1]["table"] is None:
            del out["grammar"][-1]["table"]
        text_id = None
        text_spec = (u.get("text") or TEXT_BY_UNIT.get(key)
                     or (c1_texts.TEXTS.get(key) if level == "C1" else None))
        if text_spec:
            text_id, record = build_text(lang, level, key, text_spec, unit_vocab)
            out["texts"].append(record)
        # Split the unit's words into lists of at most 20 so a vocabulary page
        # holds a full page and the book gets one printed page per list.
        per_list = 18
        n_lists = max(2, -(-len(word_ids) // per_list)) if word_ids else 0
        lists = [word_ids[i * len(word_ids) // n_lists:(i + 1) * len(word_ids) // n_lists]
                 for i in range(n_lists)] if n_lists else []
        lessons = [
            ("vocab", {"en": f"{theme['en']}: words {i + 1}", "ar": f"{theme['ar']}: كلمات {i + 1}"}, group)
            for i, group in enumerate(lists)
        ] + [
            ("grammar", {"en": g["title"][0], "ar": g["title"][1]}, []),
            ("listening", {"en": f"Listen: {theme['en'].lower()}", "ar": f"استماع: {theme['ar']}"},
             sent_ids[:LISTENING_MAX]),
        ]
        if text_id:
            lessons.append(("reading", {"en": f"Read: {theme['en']}", "ar": f"قراءة: {theme['ar']}"}, []))
        lessons.append(("review", {"en": f"Unit {order} review", "ar": f"مراجعة الوحدة {order}"}, word_ids))
        lesson_ids = []
        for n, (ltype, title, items) in enumerate(lessons, start=1):
            lid = f"{uid}.l{n:02d}"
            lesson = {"id": lid, "unitId": uid, "order": n, "type": ltype, "title": title, "items": items}
            if ltype == "grammar":
                lesson["grammarId"] = gid
            if ltype == "reading":
                lesson["textId"] = text_id
            out["lessons"].append(lesson)
            lesson_ids.append(lid)
        out["units"].append({
            "id": uid, "level": level, "order": order, "theme": theme,
            "goals": [{"en": f"Talk about {theme['en'].lower()} in {en_name}",
                       "ar": f"تتكلم عن {theme['ar']} بال{ar_name[2:]}"},
                      {"en": g["title"][0], "ar": g["title"][1]}],
            "grammarIds": [gid], "lessonIds": lesson_ids, "sharedUnitId": shared["id"],
        })
        out["writingPrompts"].append({
            "id": f"{p}write.{key}", "level": level,
            "prompt": {"en": f"Write about {theme['en'].lower()} in {en_name}: {u.get('write_en', 'describe your own experience')}.",
                       "ar": f"اكتب بال{ar_name[2:]} عن {theme['ar']}: {u.get('write_ar', 'احكي عن تجربتك')}."},
            "minWords": {"A1": 20, "A2": 40, "B1": 80, "B2": 120, "C1": 180}[level],
        })
    # The review and mock exam unit.
    last = oul["units"][-1]
    order = last["order"]
    uid = f"{p}u{order:02d}"
    all_words = [v["id"] for v in out["vocab"]]
    out["units"].append({
        "id": uid, "level": level, "order": order, "theme": last["theme"],
        "goals": [{"en": f"Show you have reached {level}", "ar": f"توري إنك وصلت لمستوى {level}"}],
        "grammarIds": [], "lessonIds": [f"{uid}.l01", f"{uid}.l02"], "sharedUnitId": last["id"],
    })
    out["lessons"].append({"id": f"{uid}.l01", "unitId": uid, "order": 1, "type": "review",
                           "title": {"en": f"{level} words review", "ar": f"مراجعة كلمات {level}"},
                           "items": all_words[::max(1, len(all_words) // 30)][:30]})
    out["lessons"].append({"id": f"{uid}.l02", "unitId": uid, "order": 2, "type": "exam",
                           "title": {"en": f"{level} exam", "ar": f"امتحان {level}"}, "items": []})
    return out


def _topup_forms(lang: str, v: dict) -> set:
    """Word forms to look for when linking a top-up word to a sentence.

    starter_v2._forms covers plurals and a few verb endings; the top-up adds
    reflexives ("sich vorstellen") and verbs whose inflected forms are what a
    sentence actually uses, so the verb part and its common endings count too."""
    forms = set(starter_v2._forms(lang, v["lemma"], v.get("plural"), v["pos"], v.get("article")))
    for f in list(forms):
        if " " in f:
            forms.update(w for w in f.split() if len(w) > 3)
    if v.get("pos") == "verb":
        for f in list(forms):
            stem = f[:-2] if f.endswith("en") else (f[:-1] if f.endswith("n") else f)
            forms.update(stem + end for end in ("e", "t", "st", "en", "et", "te", "est", "ar", "er"))
    return forms


def merge_topup(pack: dict, lang: str, taken: set) -> None:
    """Add the shared top-up rows to A1 units 1-4 and re-split their word lists."""
    col = LANG_COL[lang]
    for key, block in a1_topup.TOPUP.items():
        unit = next((u for u in pack["units"] if u["id"].endswith("." + key)), None)
        if unit is None:
            continue
        lessons = sorted([l for l in pack["lessons"] if l["unitId"] == unit["id"]], key=lambda l: l["order"])
        vocab_lessons = [l for l in lessons if l["type"] == "vocab"]
        have = {(v.get("article") or "") + "|" + v["lemma"] for v in pack["vocab"]}
        new_ids = []
        for concept, pos, en, ar, *forms in rows(block, 7):
            lemma, article, plural = parse_word(forms[col], lang)
            if f"{article or ''}|{lemma}" in have:
                continue
            e = starter_v2.vocab_entry(lang, "A1", lemma, article, plural, POS.get(pos, pos), en, ar, concept, taken)
            pack["vocab"].append(e)
            have.add(f"{article or ''}|{lemma}")
            new_ids.append(e["id"])
        if not new_ids:
            continue
        all_ids = [i for l in vocab_lessons for i in l["items"]] + new_ids
        n = max(1, -(-len(all_ids) // 18))
        theme = unit["theme"]
        # the units starter_v2.py writes carry hand-written list titles; keep them on
        # the lists that survive the re-split and only name the extra ones
        old_titles = [l.get("title", {}) for l in vocab_lessons]
        rebuilt = []
        for i in range(n):
            if i < len(old_titles) and old_titles[i].get("ar"):
                title = {"en": old_titles[i].get("en", f"{theme['en']}: words {i + 1}"),
                         "ar": old_titles[i]["ar"]}
            else:
                title = {"en": f"{theme['en']}: words {i + 1}",
                         "ar": f"{theme['ar']}: كلمات {i + 1}"}
            rebuilt.append({"id": f'{unit["id"]}.v{i + 1:02d}', "unitId": unit["id"], "order": i + 1,
                            "type": "vocab", "title": title,
                            "items": all_ids[i * len(all_ids) // n:(i + 1) * len(all_ids) // n]})
        for j, l in enumerate([l for l in lessons if l["type"] != "vocab"], start=n + 1):
            l["order"] = j
            rebuilt.append(l)
        pack["lessons"] = [l for l in pack["lessons"] if l["unitId"] != unit["id"]] + rebuilt
        unit["lessonIds"] = [l["id"] for l in rebuilt]
        review = next((l for l in rebuilt if l["type"] == "review"), None)
        if review:
            review["items"] = all_ids
        # Sentences for the new words: the app links every word in units 1-4 to at
        # least one sentence, and the printed book prints it under the word.
        new_sents = []
        for i, (en, ar, *forms) in enumerate(rows(a1_topup.SENTENCES.get(key, ""), 5), start=1):
            new_sents.append({
                "id": f'{lang}.a1.sent.{key}_t{i:02d}',
                "text": forms[LANG_COL[lang]], "translations": {"ar": ar, "en": en},
                "source": SRC, "license": LIC, "needsReview": False,
            })
        pack["sentences"].extend(new_sents)
        for v in pack["vocab"]:
            if v["id"] not in all_ids:
                continue
            forms = _topup_forms(lang, v)
            extra = [x["id"] for x in pack["sentences"] if starter_v2.uses(x["text"], forms)]
            if extra:
                have = list(v.get("sentenceIds") or [])
                v["sentenceIds"] = have + [i for i in extra if i not in have][:3]
        # starter_v2.uses() matches whole forms, which misses the inflected form a
        # sentence actually uses ("oljudet" for oljud); fall back to the plain
        # stem so every top-up word still gets its example sentence.
        for v in pack["vocab"]:
            if v["id"] in all_ids and not v.get("sentenceIds"):
                stem = v["lemma"].lower().split()[-1]
                hit = next((x["id"] for x in new_sents if stem in x["text"].lower()), None)
                if hit:
                    v["sentenceIds"] = [hit]
        print(f"  topup {lang} {key}: +{len(new_ids)} words, +{len(new_sents)} sentences")


def build_pack(lang: str, level: str, skip: set) -> dict:
    data = importlib.import_module(f"levels.{level.lower()}")
    path = APP_CONTENT_DIR / lang / f"{level.lower()}.json"
    if level == "A1":
        # Extend the starter pack (units 1-4, written by starter_v2.py).
        pack = json.loads(path.read_text(encoding="utf-8"))
        if any(u["order"] >= 5 for u in pack["units"]):
            raise SystemExit("A1 already extended: run starter_v2.py first")
        start = 5
        taken = {v["id"] for v in pack["vocab"]}
    else:
        lv = outline_level(level)
        pack = {
            "schemaVersion": 2, "lang": lang, "contentVersion": VERSION,
            "level": {"id": level, "title": lv["title"], "targetHours": lv["targetHours"],
                      "canDo": data.CAN_DO},
            "units": [], "lessons": [], "vocab": [], "sentences": [], "grammar": [],
            "texts": [], "writingPrompts": [],
            "credits": [{"name": "3Lang original content", "license": LIC}],
        }
        start = 1
        taken = set()
    if level == "A1":
        merge_topup(pack, lang, taken)
    built = build_units(lang, level, data, taken, start, skip)
    for k, v in built.items():
        pack[k].extend(v)
    pack["contentVersion"] = VERSION
    pack["units"].sort(key=lambda u: u["order"])
    return pack


def check(pack: dict) -> None:
    ids = {k: {x["id"] for x in pack[k]} for k in ("vocab", "sentences", "grammar", "texts", "lessons")}
    for l in pack["lessons"]:
        for i in l["items"]:
            assert i in ids["vocab"] or i in ids["sentences"], (l["id"], i)
        if l.get("grammarId"):
            assert l["grammarId"] in ids["grammar"], l["id"]
    for v in pack["vocab"]:
        assert v["translations"].get("ar") and v["translations"].get("en"), v["id"]
    assert len(ids["vocab"]) == len(pack["vocab"]), "duplicate vocab id"


def localize_themes(pack: dict) -> int:
    """Copy the localized unit themes from the outline into a built pack.

    The opener prints the theme in the volume's own language, so every pack
    unit needs de/nl/sv on its theme dict. The starter builds A0 and A1 units
    1-4 with its own theme table, so this runs over every pack in the app.
    """
    lv = pack["level"]["id"]
    try:
        oul = outline_level(lv)
    except KeyError:
        return 0
    tr = {u["order"]: u["theme"] for u in oul["units"] if u["theme"].get("de")}
    n = 0
    for u in pack.get("units", []):
        t = tr.get(u.get("order"))
        if not t or not u.get("theme"):
            continue
        for k in ("de", "nl", "sv"):
            if t.get(k):
                u["theme"][k] = t[k]
        n += 1
    return n


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", choices=LANGS, action="append")
    ap.add_argument("--level", choices=LEVELS, action="append")
    args = ap.parse_args()
    langs = args.lang or list(LANGS)
    if args.level is None or "A1" in args.level:
        starter_v2.main()  # fresh A0 and A1 units 1-4
    levels = args.level or [l for l in LEVELS if (ROOT / "content/data/levels" / f"{l.lower()}.py").exists()]
    for level in levels:
        skip = skipped_concepts(level, importlib.import_module(f"levels.{level.lower()}"))
        for lang in (LANGS if level == "A1" else langs):  # A1 is rebuilt whole
            pack = enrich_mod.enrich(build_pack(lang, level, skip))
            check(pack)
            out = APP_CONTENT_DIR / lang / f"{level.lower()}.json"
            out.write_text(json.dumps(pack, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"wrote {out.relative_to(ROOT)}: {len(pack['units'])} units, {len(pack['vocab'])} words, "
                  f"{len(pack['sentences'])} sentences, {len(pack['lessons'])} lessons")
    # Enrich every pack in the app, including A0 and the A1 starter units,
    # so the book fields exist everywhere they are read.
    for lang in LANGS:
        for f in sorted((APP_CONTENT_DIR / lang).glob("*.json")):
            p = json.loads(f.read_text(encoding="utf-8"))
            p = enrich_mod.enrich(p)
            localize_themes(p)
            f.write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")

    # Rebuild the contrast dictionary over every pack in the app.
    packs = {}
    for lang in LANGS:
        for f in sorted((APP_CONTENT_DIR / lang).glob("*.json")):
            p = json.loads(f.read_text(encoding="utf-8"))
            packs[(lang, p["level"]["id"])] = p
    c = starter_v2.build_contrast(packs)
    (APP_CONTENT_DIR / "contrast.json").write_text(json.dumps(c, ensure_ascii=False, indent=1), encoding="utf-8")
    kinds = {}
    for e in c["entries"]:
        kinds[e["kind"]] = kinds.get(e["kind"], 0) + 1
    print(f"wrote app/assets/content/contrast.json: {kinds}")
    plain_arrows()


# The app's bundled fonts (Noto Sans Arabic plus the web default) have no
# arrow glyphs, so arrows would show as empty boxes. In Arabic text the
# examples on both sides are German, Dutch or Swedish, so the arrow sits in a
# left-to-right run: "->" reads the right way in both UI languages.
ARROWS = {"\u2192": "->", "\u2190": "->"}


def plain_arrows() -> None:
    files = [APP_CONTENT_DIR / "contrast.json"]
    for lang in LANGS:
        files += sorted((APP_CONTENT_DIR / lang).glob("*.json"))
    for f in files:
        text = f.read_text(encoding="utf-8")
        new = text
        for a, b in ARROWS.items():
            new = new.replace(a, b)
        if new != text:
            f.write_text(new, encoding="utf-8")


if __name__ == "__main__":
    main()
