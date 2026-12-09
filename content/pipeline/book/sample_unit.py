"""Render one unit as a design sample: the unit's own pages, plus two drawn
diagrams that teach the unit's own material.

    python content/pipeline/book/sample_unit.py --lang de --level A1 --unit 4 --pdf

Everything here is vector: the diagrams are SVG written in code, so they carry
the book's licence, print sharp at any size, and only their labels change
between the German, Dutch and Swedish volumes.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_book as rb  # noqa: E402

INK = "#1c2b29"
TEAL = "#2A7B76"
LIGHT = "#8FC7C1"
ORANGE = "#C87D28"
PAPER = "#F8F7F4"
SAND = "#f3efe6"
LAT = '"Liberation Sans", "Noto Sans", sans-serif'
ARF = '"Noto Naskh Arabic", serif'

CAPTION = {
    "de": ("Wortfeld: Essen und Trinken, sortiert nach Artikel",
           "حقل الكلمات: الأكل والشرب مرتب حسب أداة التعريف"),
    "nl": ("Woordveld: eten en drinken, gesorteerd op lidwoord",
           "حقل الكلمات: الأكل والشرب مرتب حسب أداة التعريف"),
    "sv": ("Ordfält: mat och dryck, sorterat efter artikel",
           "حقل الكلمات: الأكل والشرب مرتب حسب أداة التعريف"),
}
FRAME_TITLE = {
    "de": "Satzrahmen: das Verb steht an Position 2",
    "nl": "Zinsframe: het werkwoord staat op positie 2",
    "sv": "Satsram: verbet står på position 2",
}
FRAME_AR = "تركيب الجملة: الفعل في المكان التاني"
FRAME_ROWS = {
    "de": [("Ich", "esse", "einen Apfel"), ("Ich", "möchte", "einen Kaffee"),
           ("Er", "trinkt", "das Wasser")],
    "nl": [("Ik", "eet", "een appel"), ("Ik", "wil", "een koffie"),
           ("Hij", "drinkt", "het water")],
    "sv": [("Jag", "äter", "ett äpple"), ("Jag", "vill ha", "en kaffe"),
           ("Han", "dricker", "vattnet")],
}
SLOTS = {
    "de": ("Position 1 · Subjekt", "Position 2 · Verb", "Position 3 · Objekt"),
    "nl": ("Positie 1 · onderwerp", "Positie 2 · werkwoord", "Positie 3 · object"),
    "sv": ("Position 1 · subjekt", "Position 2 · verb", "Position 3 · objekt"),
}
NOTE = {
    "de": ("Nach essen, trinken und möchten steht das Objekt im Akkusativ. "
           "Der bestimmte Artikel der wird den, der unbestimmte ein wird einen; "
           "die und das bleiben unverändert.",
           "بعد أفعال الأكل والشرب والرغبة المفعول بياخد حالة النصب: أداة التعريف المذكرة بتتغير، والمؤنثة والمحايدة بتفضل زي ما هما.",
           "der → den · ein → einen · die / das unverändert"),
    "nl": ("Na eten, drinken en willen verandert het lidwoord niet: de en het blijven staan. "
           "Alleen het onderwerp verandert.",
           "بعد أفعال الأكل والشرب والرغبة أداة التعريف ما بتتغيرش، واللي بيتغير هو الفاعل.",
           "de / het blijven staan · ik eet, hij eet"),
    "sv": ("Efter äta, dricka och vilja ändras inte artikeln: en och ett står kvar. "
           "Objektet kommer efter verbet, och verbet har samma form för jag och han.",
           "بعد أفعال الأكل والشرب والرغبة أداة التعريف ما بتتغيرش، والمفعول بيجي بعد الفعل.",
           "en / ett står kvar · jag äter, han äter"),
}
ARTICLE_COLOUR = {"der": TEAL, "die": ORANGE, "das": LIGHT,
                  "de": TEAL, "het": ORANGE, "en": TEAL, "ett": ORANGE}


def svg_wrap(w: int, h: int, parts: list[str]) -> str:
    """The live area is 141mm wide, so the drawing is sized in millimetres and
    the viewBox only decides the proportions: type stays at about 8.5pt."""
    return (f'<div style="direction:ltr;width:141mm;overflow:visible">'
            f'<svg viewBox="0 0 {w} {h}" width="141mm" height="{round(141 * h / w, 1)}mm" '
            'style="display:block" xmlns="http://www.w3.org/2000/svg">'
            + "".join(parts) + "</svg></div>")


def wrap(text: str, width: int) -> list[str]:
    lines, line = [], ""
    for word in text.split():
        if len(line) + len(word) + 1 > width:
            lines.append(line)
            line = word
        else:
            line = f"{line} {word}".strip()
    if line:
        lines.append(line)
    return lines


def esc(s: str) -> str:
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


DRILL = {
    "de": ([("der", "___ Brot"), ("der", "___ Käse"), ("die", "___ Wurst"),
            ("das", "___ Ei"), ("der", "___ Kaffee"), ("die", "___ Milch")],
           [("Ich ___ einen Apfel. (essen)", "esse"), ("Er ___ Wasser. (trinken)", "trinkt"),
            ("Ich ___ einen Kaffee. (möchten)", "möchte"), ("Wir ___ Brot. (essen)", "essen"),
            ("Sie ___ Tee. (trinken)", "trinkt"), ("Ich ___ keinen Hunger. (haben)", "habe")]),
    "nl": ([("de", "___ brood"), ("de", "___ kaas"), ("de", "___ worst"),
            ("het", "___ ei"), ("de", "___ koffie"), ("de", "___ melk")],
           [("Ik ___ een appel. (eten)", "eet"), ("Hij ___ water. (drinken)", "drinkt"),
            ("Ik ___ een koffie. (willen)", "wil"), ("Wij ___ brood. (eten)", "eten"),
            ("Zij ___ thee. (drinken)", "drinkt"), ("Ik ___ geen honger. (hebben)", "heb")]),
    "sv": ([("ett", "___ bröd"), ("en", "___ ost"), ("en", "___ korv"),
            ("ett", "___ ägg"), ("en", "___ kaffe"), ("en", "___ mjölk")],
           [("Jag ___ ett äpple. (äta)", "äter"), ("Han ___ vatten. (dricka)", "dricker"),
            ("Jag ___ en kaffe. (vilja)", "vill"), ("Vi ___ bröd. (äta)", "äter"),
            ("Hon ___ te. (dricka)", "dricker"), ("Jag ___ inte hungrig. (vara)", "är")]),
}
DRILL_TITLE = {
    "de": ("Übung: der, die oder das?", "Setz das Verb an Position 2"),
    "nl": ("Oefening: de of het?", "Zet het werkwoord op positie 2"),
    "sv": ("Övning: en eller ett?", "Sätt verbet på position 2"),
}
DRILL_AR = "تمرين: اكتب أداة التعريف الصحيحة، وبعدها حط الفعل في مكانه"


def drill_html(lang: str, which: int) -> str:
    """Six items beside the drawing, answers in small type at the foot."""
    items = DRILL[lang][which]
    title = DRILL_TITLE[lang][which]
    head = (f'<div style="margin-top:6mm;border-top:0.4pt solid #d9d3c6;padding-top:3mm">'
            f'<div class="lat" style="font-size:7.4pt;letter-spacing:0.12em;color:{TEAL};'
            f'margin-bottom:2mm">{esc(title.upper())}</div>')
    cells = "".join(
        f'<div class="lat" style="width:48%;font-size:9.6pt;margin:0 0 1.6mm 0">'
        f'<span style="color:{ORANGE};font-weight:700">{i + 1}.</span> {esc(text)}</div>'
        for i, item in enumerate(items)
        if (text := item[1] if which == 0 else item[0]) or True)
    answers = " · ".join(f"{i + 1}. {a}" for i, a in enumerate(items))
    tail = (f'<div class="lat" style="display:flex;flex-wrap:wrap;justify-content:space-between">'
            f'{cells}</div>'
            f'<div class="lat" style="margin-top:2mm;font-size:7.2pt;color:#8b9a97">'
            f'{esc("Lösungen" if lang == "de" else "Antwoorden" if lang == "nl" else "Facit")}: '
            f'{esc(answers)}</div></div>')
    return head + tail


def unit_words(lang: str, level: str, order: int) -> list[dict]:
    pack = rb.load(lang, level)
    unit = next(u for u in pack["units"] if u["order"] == order)
    lessons = sorted([l for l in pack["lessons"] if l["unitId"] == unit["id"]],
                     key=lambda l: l["order"])
    by_id = {w["id"]: w for w in pack["vocab"]}
    return [by_id[i] for l in lessons if l["type"] == "vocab" for i in l["items"] if i in by_id]


def svg_wordfield(lang: str, words: list[dict]) -> str:
    """Three shelves, one per article, each holding the unit's nouns."""
    groups: dict[str, list[str]] = {}
    for w in words:
        if w.get("article"):
            groups.setdefault(w["article"], []).append(w["lemma"])
    order = [a for a in ("der", "die", "das", "de", "het", "en", "ett") if a in groups]
    title, ar = CAPTION[lang]
    W = 420
    y = 0
    parts = [f'<text x="0" y="14" font-family={LAT!r} font-size="8.4" letter-spacing="1.6" '
             f'fill="{TEAL}">{esc(title.upper())}</text>',
            ]
    y = 34
    for art in order:
        items = groups[art]
        colour = ARTICLE_COLOUR.get(art, TEAL)
        rows = [items[i:i + 3] for i in range(0, len(items), 3)]
        h = 30 + len(rows) * 30
        parts.append(f'<rect x="0" y="{y}" width="{W}" height="{h}" rx="7" fill="{SAND}"/>')
        parts.append(f'<rect x="0" y="{y}" width="4" height="{h}" rx="2" fill="{colour}"/>')
        parts.append(f'<text x="18" y="{y + 22}" font-family={LAT!r} font-size="15" '
                     f'font-weight="700" fill="{colour}">{esc(art)}</text>')
        parts.append(f'<text x="{W - 14}" y="{y + 20}" text-anchor="end" font-family={LAT!r} '
                     f'font-size="7.6" fill="#8b9a97">{len(items)}</text>')
        for r, row in enumerate(rows):
            for c, word in enumerate(row):
                x = 74 + c * 116
                yy = y + 8 + r * 30
                wbox = 108
                parts.append(f'<rect x="{x}" y="{yy}" width="{wbox}" height="22" rx="11" '
                             f'fill="#ffffff" stroke="{colour}" stroke-opacity="0.45"/>')
                parts.append(f'<text x="{x + wbox / 2}" y="{yy + 15}" text-anchor="middle" '
                             f'font-family={LAT!r} font-size="9.4" fill="{INK}">{esc(word)}</text>')
        y += h + 10
    return svg_wrap(W, y, parts)


def svg_frame(lang: str) -> str:
    """The sentence frame the unit's grammar teaches: subject, verb, object."""
    rows = FRAME_ROWS[lang]
    s1, s2, s3 = SLOTS[lang]
    note, note_ar, note_lat = NOTE[lang]
    W = 420
    parts = [f'<text x="0" y="14" font-family={LAT!r} font-size="8.4" letter-spacing="1.6" '
             f'fill="{TEAL}">{esc(FRAME_TITLE[lang].upper())}</text>',
             f'<text x="{W}" y="16" text-anchor="end" direction="rtl" font-family={ARF!r} '
             f'font-size="11" fill="#6b7b78">{esc(FRAME_AR)}</text>']
    head_y = 34
    for i, (label, x, w) in enumerate(((s1, 0, 150), (s2, 168, 120), (s3, 300, 174))):
        parts.append(f'<text x="{x + 6}" y="{head_y + 10}" font-family={LAT!r} font-size="7.0" '
                     f'letter-spacing="0.4" fill="#8b9a97">{esc(label.upper())}</text>')
    y = head_y + 18
    for r, (a, b, c) in enumerate(rows):
        fill = "#ffffff" if r % 2 == 0 else PAPER
        parts.append(f'<rect x="0" y="{y}" width="{W}" height="42" rx="8" fill="{fill}" '
                     f'stroke="#e3ded2"/>')
        for (text, x, w, colour, size, bold) in (
                (a, 6, 150, INK, 13, "400"),
                (b, 174, 116, TEAL, 14, "700"),
                (c, 306, 168, INK, 13, "400")):
            parts.append(f'<text x="{x}" y="{y + 27}" font-family={LAT!r} font-size="{size}" '
                         f'font-weight="{bold}" fill="{colour}">{esc(text)}</text>')
        parts.append(f'<path d="M158 {y + 21} h6" stroke="{LIGHT}" stroke-width="2"/>')
        parts.append(f'<path d="M290 {y + 21} h6" stroke="{LIGHT}" stroke-width="2"/>')
        y += 50
    y += 6
    lines = wrap(note, 84)
    box_h = 26 + len(lines) * 16 + 18
    parts.append(f'<rect x="0" y="{y}" width="{W}" height="{box_h}" rx="8" fill="{SAND}"/>')
    parts.append(f'<rect x="0" y="{y}" width="4" height="{box_h}" rx="2" fill="{ORANGE}"/>')
    for i, line in enumerate(lines):
        parts.append(f'<text x="18" y="{y + 22 + i * 16}" font-family={LAT!r} font-size="9.6" '
                     f'fill="{INK}">{esc(line)}</text>')
    # the target-language forms sit on their own LTR line, so the Arabic note
    # never has to carry a Latin run through bidi
    parts.append(f'<text x="18" y="{y + 22 + len(lines) * 16 + 4}" font-family={LAT!r} '
                 f'font-size="9.2" font-weight="700" fill="{TEAL}">{esc(note_lat)}</text>')
    return svg_wrap(W, y + box_h + 10, parts)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", default="de")
    ap.add_argument("--level", default="A1")
    ap.add_argument("--unit", type=int, default=4)
    ap.add_argument("--out", default="/tmp/books-sample")
    ap.add_argument("--pdf", action="store_true")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    pages, _meta = rb.build(args.lang, args.level, args.unit,
                            include_cover=True, include_back=False)
    words = unit_words(args.lang, args.level, args.unit)
    extra = [
        rb.page(f'<div style="margin-top:8mm">'
                f'<div class="ar" style="margin:0 0 3mm 0">{esc(CAPTION[args.lang][1])}</div>'
                f'{svg_wordfield(args.lang, words)}{drill_html(args.lang, 0)}</div>',
                runhead=f"3LANG · {rb.LANG_UP[args.lang]} {args.level}", side="even"),
        rb.page(f'<div style="margin-top:8mm">'
                f'<div class="ar" style="margin:0 0 3mm 0">{esc(FRAME_AR)}</div>'
                f'{svg_frame(args.lang)}'
                f'<div class="ar" style="margin-top:4mm">{esc(NOTE[args.lang][1])}</div>'
                f'{drill_html(args.lang, 1)}</div>',
                runhead=f"3LANG · {rb.LANG_UP[args.lang]} {args.level}", side="odd"),
    ]
    pages = pages[:2] + extra + pages[2:]
    html = rb.assemble(pages, args.lang, args.level,
                       f"3Lang {rb.LANG_AR[args.lang]} {args.level} · unit {args.unit} sample")
    name = f"{args.lang}-{args.level}-u{args.unit:02d}-design"
    target = out / f"{name}.html"
    target.write_text(html, encoding="utf-8")
    print(target)
    if args.pdf:
        pdf = out / f"{name}.pdf"
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
                        "--no-pdf-header-footer", "--virtual-time-budget=8000",
                        f"--print-to-pdf={pdf}", str(target)], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(pdf)


if __name__ == "__main__":
    main()
