#!/usr/bin/env python3
"""Render a sample unit of the printed 3Lang course book from the app content.

    python3 book/build_book.py --lang de --level A1 --unit 1 --out book/out

Reads app/assets/content/{lang}/{level}.json (the same file the Flutter app
ships) plus the other two languages for the contrast column, and writes
book/out/<lang>-<level>-sample.html. Print it with headless Chrome:

    google-chrome --headless=new --no-sandbox --no-pdf-header-footer \
        --print-to-pdf=book/out/de-A1-sample.pdf book/out/de-A1-sample.html

Page geometry: trim 176 x 250 mm (B5), 3 mm bleed, 7 mm crop-mark area,
mirrored margins (inside 20 mm, outside 15 mm, top 16 mm, bottom 18 mm).

Arabic/Latin mixing: every Latin run inside Arabic text is wrapped in an
isolated LTR span, otherwise the bidi algorithm reorders it (see bi()).
Arabic display type is Noto Naskh: Noto Kufi Arabic draws the isolated waw
as a closed bowl with a tail, which reads as a Latin "g" next to German.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT = ROOT / "app" / "assets" / "content"
OUT_DIR = Path(__file__).resolve().parent / "out"

POS_AR = {
    "noun": "اسم", "verb": "فعل", "adjective": "صفة", "adverb": "ظرف",
    "phrase": "عبارة", "interjection": "تعبير", "pronoun": "ضمير",
    "preposition": "حرف جر", "conjunction": "حرف ربط", "numeral": "عدد",
}
TYPE_AR = {
    "vocab": "كلمات", "grammar": "جرامر", "listening": "استماع",
    "reading": "قراءة", "review": "مراجعة", "exam": "امتحان",
}
LANG_AR = {"de": "الألمانية", "nl": "الهولندية", "sv": "السويدية"}
# Runhead label in the volume's own language: the header of a Swedish volume
# must not say DEUTSCH.
LANG_UP = {"de": "DEUTSCH", "nl": "NEDERLANDS", "sv": "SVENSKA"}
TARGET_AR = {"de": "الألماني", "nl": "الهولندي", "sv": "السويدي"}
EX_LABEL = {"de": ("ÜBUNGEN", "AUFGABEN"), "nl": ("OEFENINGEN", "OPGAVEN"),
            "sv": ("ÖVNINGAR", "UPPGIFTER")}
CLOZE_LABEL = {"de": ("LÜCKEN", "SÄTZE"), "nl": ("GATEN", "ZINNEN"),
               "sv": ("LUCKOR", "MENINGAR")}
LISTEN_LABEL = {"de": ("HÖREN & DIKTAT", "SÄTZE"), "nl": ("LUISTEREN & DICTEE", "ZINNEN"),
                "sv": ("LYSSNA & DIKTAT", "MENINGAR")}

LATIN_LETTER = re.compile(r"[A-Za-z\u00C0-\u024F]")
ARABIC_LETTER = re.compile(r"[\u0621-\u064A\u066E-\u06D3\u0671-\u06D5]")
LATIN_RUN = re.compile(r"[A-Za-z\u00C0-\u024F][A-Za-z\u00C0-\u024F'’\-.,!?()]*")

CSS = r"""
@page { size: 196mm 270mm; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body {
  -webkit-print-color-adjust: exact; print-color-adjust: exact;
  color: #20272A; background: #fff;
  font-family: "Noto Serif", "Liberation Serif", serif;
}
.page { position: relative; width: 196mm; height: 270mm; overflow: hidden; background: #fff; }
.page + .page { break-before: page; }
.trim { position: absolute; left: 10mm; top: 10mm; width: 176mm; height: 250mm; overflow: visible; }
.bleedbg { position: absolute; left: 7mm; top: 7mm; width: 182mm; height: 256mm; }
.inner { position: absolute; inset: 0; padding-top: 15mm; padding-bottom: 17mm; }
.odd .inner { padding-left: 20mm; padding-right: 15mm; }
.even .inner { padding-left: 15mm; padding-right: 20mm; }
.mark { position: absolute; background: #000; }

/* type */
.ar { font-family: "Noto Naskh Arabic", serif; font-size: 10.4pt; line-height: 1.95; direction: rtl; text-align: right; }
.ar-s { font-family: "Noto Naskh Arabic", serif; font-size: 9.2pt; line-height: 1.8; direction: rtl; }
.de { font-family: "Noto Serif", "Liberation Serif", serif; font-size: 9.8pt; line-height: 1.5;
      direction: ltr; unicode-bidi: isolate; }
.lat { font-family: "Liberation Sans", "Noto Sans", sans-serif; direction: ltr; unicode-bidi: isolate; }
.lr { direction: ltr; unicode-bidi: isolate; font-family: "Noto Serif", serif; font-size: 0.94em; }
h1.ar-h { font-family: "Noto Naskh Arabic", serif; font-weight: 700; font-size: 21pt; line-height: 1.5;
          margin: 0 0 1mm 0; color: #20272A; }
h2.ar-h { font-family: "Noto Naskh Arabic", serif; font-weight: 700; font-size: 13pt; line-height: 1.6;
          margin: 0 0 2mm 0; color: #20272A; }
h3.ar-h { font-family: "Noto Naskh Arabic", serif; font-weight: 700; font-size: 10.4pt; margin: 0 0 1.4mm 0; }
.kicker { font-family: "Noto Naskh Arabic", serif; font-weight: 600; font-size: 8.6pt; color: #2A7B76;
          margin: 0 0 1.2mm 0; }
.kicker-lat { font-family: "Liberation Sans", sans-serif; font-size: 7.1pt; letter-spacing: 0.12em;
              text-transform: uppercase; color: #93a09d; direction: ltr; unicode-bidi: isolate;
              text-align: left; }
p { margin: 0 0 2.2mm 0; }
.small { font-size: 8.2pt; line-height: 1.6; color: #5c6764; }
.latin-note { font-family: "Liberation Sans", sans-serif; font-size: 7.4pt; color: #93a09d; }

/* furniture */
.runhead { position: absolute; top: 8mm; font-size: 7pt; letter-spacing: 0.1em; text-transform: uppercase;
           color: #9aa5a2; }
.runhead.ar-h { font-family: "Noto Naskh Arabic", serif; text-transform: none; letter-spacing: 0;
                font-size: 8.2pt; color: #8a9693; }
.odd .runhead { right: 15mm; }
.even .runhead { left: 15mm; }
.folio { position: absolute; bottom: 8mm; font-family: "Liberation Sans", sans-serif; font-size: 8.5pt; color: #2A7B76; }
.odd .folio { right: 15mm; }
.even .folio { left: 15mm; }
.folio .unitno { color: #9aa5a2; margin-inline-start: 2.5mm; font-family: "Noto Naskh Arabic", serif; font-size: 8pt; }
.rule { height: 0.3mm; background: #dde5e2; margin: 0 0 3mm 0; }
.rule.teal { background: #2A7B76; height: 0.6mm; width: 22mm; margin: 1.5mm 0 4mm 0; }

/* tables */
table { width: 100%; border-collapse: collapse; direction: rtl; }
th { font-family: "Noto Naskh Arabic", serif; font-weight: 700; font-size: 8pt; color: #5c6764;
     text-align: right; padding: 0 1.5mm 1.4mm 1.5mm; border-bottom: 0.4mm solid #2A7B76; }
td { padding: 1.3mm 1.5mm; border-bottom: 0.2mm solid #e3e9e7; vertical-align: top; }
td.num { font-family: "Liberation Sans", sans-serif; font-size: 7pt; color: #b3bcb9; text-align: left; width: 7mm; }
.der { color: #2F5DA8; } .die { color: #B23A34; } .das { color: #2E7D4F; }
.word { font-family: "Noto Serif", serif; font-size: 10.2pt; font-weight: 600; direction: ltr; unicode-bidi: isolate; }
.plural { font-family: "Noto Serif", serif; font-size: 7.8pt; color: #8a9693; direction: ltr; unicode-bidi: isolate; }
.pos { font-family: "Noto Naskh Arabic", serif; font-size: 7.8pt; color: #8a9693; }
.mean { font-family: "Noto Naskh Arabic", serif; font-size: 9.8pt; }
.vt td { padding: 0.55mm 1.5mm; }
.vt .word { line-height: 1.15; }
.vt .plural { line-height: 1.05; }
.vt .sister { line-height: 1.12; }
.vt .mean { line-height: 1.15; }
.sister { font-family: "Noto Serif", serif; font-size: 7.2pt; color: #9aa5a2; direction: ltr;
          unicode-bidi: isolate; line-height: 1.4; }

/* boxes */
.box { background: #F2F7F5; border-inline-start: 0.8mm solid #8FC7C1; padding: 3mm 3.5mm; margin: 0 0 3mm 0; }
.box.orange { background: #FBF3E8; border-inline-start-color: #C87D28; }
.box.grey { background: #F8F7F4; border-inline-start-color: #d8d3c9; }
.box h3 { font-family: "Noto Naskh Arabic", serif; font-weight: 700; font-size: 9.6pt; margin: 0 0 1.6mm 0; color: #20272A; }
.box p, .box li { font-family: "Noto Naskh Arabic", serif; font-size: 9pt; line-height: 1.85; }
.box ul, .box ol { margin: 0; padding-inline-start: 5mm; }
.box li { margin-bottom: 0.8mm; }

/* cover */
.cover .trim { background: #2A7B76; }
.cover .bleedbg { background: #2A7B76; }
.cover-wordmark { position: absolute; right: 14mm; top: 13mm; font-family: "Liberation Sans", sans-serif;
                  font-weight: 700; font-size: 12pt; letter-spacing: 0.16em; color: #F8F7F4; direction: ltr; }
.cover-wordmark span { color: #8FC7C1; }
.cover-kicker { position: absolute; right: 14mm; top: 44mm; font-family: "Noto Naskh Arabic", serif;
                font-size: 10pt; color: #8FC7C1; }
.cover-title { position: absolute; right: 14mm; top: 50mm; font-family: "Noto Naskh Arabic", serif;
               font-weight: 700; font-size: 40pt; line-height: 1.35; color: #F8F7F4; }
.cover-bar { position: absolute; right: 14mm; top: 92mm; width: 34mm; height: 0.9mm; background: #C87D28; }
.cover-latin { position: absolute; right: 14mm; top: 96mm; font-family: "Noto Serif", serif; font-size: 14pt;
               color: #F8F7F4; direction: ltr; }
.cover-sub { position: absolute; right: 14mm; top: 108mm; width: 116mm; font-family: "Noto Naskh Arabic", serif;
             font-size: 12pt; line-height: 1.9; color: #DCEAE7; }
.cover-motif { position: absolute; left: 22mm; top: 116mm; width: 54mm; height: 54mm; opacity: 0.22; }
.cover-level { position: absolute; left: 11mm; bottom: 34mm; font-family: "Liberation Sans", sans-serif;
               font-weight: 700; font-size: 128pt; line-height: 0.8; color: rgba(248,247,244,0.15); direction: ltr; }
.cover-foot { position: absolute; right: 14mm; bottom: 18mm; width: 118mm; font-family: "Noto Naskh Arabic", serif;
              font-size: 8.2pt; line-height: 1.95; color: #BBD4CF; }
.cover-badge { position: absolute; left: 14mm; top: 13mm; font-family: "Liberation Sans", sans-serif; font-size: 7pt;
               letter-spacing: 0.12em; color: #8FC7C1; direction: ltr; }

/* opener */
.goal-list { font-family: "Noto Naskh Arabic", serif; font-size: 9.8pt; line-height: 1.9; margin: 0;
             padding-inline-start: 4.5mm; }
.goal-list li { margin-bottom: 1.2mm; }
.toc { width: 100%; border-collapse: collapse; direction: rtl; }
.toc td { border-bottom: 0.2mm solid #e3e9e7; padding: 1.6mm 0; vertical-align: middle; }
.toc .t-type { font-family: "Noto Naskh Arabic", serif; font-size: 7.6pt; color: #2A7B76; width: 52mm; text-align: left; }
.toc .t-title { font-family: "Noto Naskh Arabic", serif; font-size: 9.6pt; width: 62mm; }
.toc .t-page { font-family: "Liberation Sans", sans-serif; font-size: 8pt; color: #8a9693; width: 12mm; text-align: left; }
.statgrid { display: flex; gap: 2.5mm; margin-top: 3.5mm; }
.stat { flex: 1; background: #F2F7F5; padding: 2.4mm 1mm; text-align: center; }
.stat .n { font-family: "Liberation Sans", sans-serif; font-weight: 700; font-size: 14pt; color: #2A7B76; direction: ltr; }
.stat .l { font-family: "Noto Naskh Arabic", serif; font-size: 7.4pt; color: #6E7B78; }
.band { background: #F8F7F4; padding: 4mm 4.5mm; display: flex; gap: 5mm; align-items: center; }
.band .txt { flex: 1; }
.motif { width: 26mm; height: 26mm; flex: none; }

/* grammar */
.conj { width: 100%; border-collapse: collapse; direction: ltr; font-family: "Noto Serif", serif; }
.conj th { font-family: "Liberation Sans", sans-serif; font-size: 7.6pt; color: #5c6764; text-align: left;
           border-bottom: 0.4mm solid #C87D28; padding: 0 2mm 1.4mm 0; }
.conj td { font-size: 9.2pt; padding: 1.25mm 2mm 1.25mm 0; border-bottom: 0.2mm solid #eceeed; }
.conj td:first-child { color: #8a9693; font-size: 8.4pt; width: 24mm; }
.ex { display: flex; flex-wrap: wrap; gap: 0 5mm; }
.ex div { width: 66mm; font-family: "Noto Serif", serif; font-size: 9.6pt; direction: ltr; unicode-bidi: isolate;
          padding: 3mm 0 2mm 0; border-bottom: 0.2mm dotted #c9d3d0; margin-bottom: 3.5mm; }
.ex .no { font-family: "Liberation Sans", sans-serif; font-size: 7.6pt; color: #C87D28; margin-inline-end: 1.8mm; }
.sentlist { counter-reset: s; }
.sentrow { display: flex; gap: 3mm; padding: 2mm 0; border-bottom: 0.2mm solid #e8eeec; align-items: baseline; }
.sentrow .sn { font-family: "Liberation Sans", sans-serif; font-size: 7.6pt; color: #C87D28; width: 5mm; flex: none; }
.sentrow .de { flex: 1; }
.sentrow .mean { font-size: 9pt; color: #5c6764; width: 58mm; flex: none; }
.dict { border-bottom: 0.2mm dotted #c9d3d0; height: 8mm; }

/* reading */
.textde { font-family: "Noto Serif", serif; font-size: 11.2pt; line-height: 1.75; direction: ltr;
          unicode-bidi: isolate; text-align: left; }
.textde .p { margin-bottom: 2.6mm; }
.chips { display: flex; flex-wrap: wrap; gap: 1.6mm; }
.chip { border: 0.25mm solid #cfdad7; border-radius: 1.5mm; padding: 0.8mm 2mm; font-family: "Noto Naskh Arabic", serif;
        font-size: 8.8pt; }
.chip b { font-family: "Noto Serif", serif; font-size: 8.8pt; font-weight: 600; direction: ltr; unicode-bidi: isolate; }
.q { margin-bottom: 2.6mm; }
.q .qq { font-family: "Noto Serif", serif; font-size: 9.6pt; direction: ltr; unicode-bidi: isolate; margin-bottom: 0.8mm; }
.q .qn { font-family: "Liberation Sans", sans-serif; font-size: 7.6pt; color: #C87D28; margin-inline-end: 1.8mm; }
.q .opts { font-family: "Noto Serif", serif; font-size: 9pt; color: #47524f; direction: ltr; unicode-bidi: isolate; }

/* review */
.check { width: 100%; border-collapse: collapse; direction: rtl; }
.check td { font-size: 8.8pt; padding: 1.5mm 1.2mm; border-bottom: 0.2mm solid #eef2f0; vertical-align: baseline; }
.check .cb { width: 5mm; }
.bx { display: inline-block; width: 2.6mm; height: 2.6mm; border: 0.25mm solid #9fb3ae;
      border-radius: 0.4mm; vertical-align: -0.4mm; }
.check .w { font-family: "Noto Serif", serif; font-size: 9.2pt; direction: ltr; unicode-bidi: isolate; }
.check .mean { font-size: 9pt; }
.cando { font-family: "Noto Naskh Arabic", serif; font-size: 9.2pt; line-height: 1.9; }
.cando li { margin-bottom: 1.2mm; }

/* back matter */
.two-col { display: flex; gap: 6mm; }
.two-col > div { flex: 1; }
.answers { font-family: "Liberation Sans", sans-serif; font-size: 8.4pt; direction: ltr; unicode-bidi: isolate; color: #20272A; }
.answers span { display: inline-block; width: 31mm; margin-bottom: 1.4mm; }
.answers i { color: #C87D28; font-style: normal; }
.idx { width: 100%; border-collapse: collapse; direction: rtl; }
.idx td { font-size: 8.6pt; padding: 1.1mm 1.5mm; border-bottom: 0.2mm dotted #dde4e2; vertical-align: baseline; }
.idx .w { font-family: "Noto Serif", serif; font-size: 9pt; direction: ltr; unicode-bidi: isolate; width: 36mm; text-align: right; }
.idx .p { font-family: "Liberation Sans", sans-serif; font-size: 7.6pt; color: #8a9693; width: 11mm; text-align: left; }
.colophon { font-family: "Noto Naskh Arabic", serif; font-size: 7.8pt; line-height: 1.85; color: #5c6764; }
"""

MARKS = (
    '<div class="mark" style="left:10mm;top:0;width:0.25mm;height:7mm"></div>'
    '<div class="mark" style="left:0;top:10mm;height:0.25mm;width:7mm"></div>'
    '<div class="mark" style="right:10mm;top:0;width:0.25mm;height:7mm"></div>'
    '<div class="mark" style="right:0;top:10mm;height:0.25mm;width:7mm"></div>'
    '<div class="mark" style="left:10mm;bottom:0;width:0.25mm;height:7mm"></div>'
    '<div class="mark" style="left:0;bottom:10mm;height:0.25mm;width:7mm"></div>'
    '<div class="mark" style="right:10mm;bottom:0;width:0.25mm;height:7mm"></div>'
    '<div class="mark" style="right:0;bottom:10mm;height:0.25mm;width:7mm"></div>'
)

MOTIF = """<svg class="motif" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
<rect x="6" y="18" width="52" height="40" rx="12" fill="#C87D28" opacity="0.9" transform="rotate(-10 32 38)"/>
<rect x="38" y="30" width="50" height="40" rx="12" fill="#8FC7C1" opacity="0.9" transform="rotate(9 63 50)"/>
<rect x="22" y="44" width="46" height="34" rx="12" fill="#2A7B76" opacity="0.85"/>
</svg>"""

COVER_MOTIF = MOTIF.replace('class="motif"', 'class="cover-motif"').replace(
    '#C87D28', '#F8F7F4').replace('#8FC7C1', '#FFFFFF').replace('#2A7B76" opacity="0.85', '#8FC7C1" opacity="0.85')


WORDS_LABEL = {"de": "WÖRTER", "nl": "WOORDEN", "sv": "ORD"}
# one language per volume on the vocabulary pages: the lesson title is
# English, so the kicker carries a localized label instead
VOCAB_KICKER = {"de": ("WORTLISTE", "WÖRTER"), "nl": ("WOORDENLIJST", "WOORDEN"),
                "sv": ("ORDLISTA", "ORD")}
UNIT_WORD = {"de": "EINHEIT", "nl": "EENHEID", "sv": "ENHET"}


def bi(text: str) -> str:
    """Escape Arabic text and isolate every Latin run so bidi can't reorder it.

    Handles Latin runs glued to Arabic letters ("وde gift"), which the repo's
    Arabic strings contain and which print without an isolation layer.
    """
    def wrap_run(match: re.Match) -> str:
        return f'<span class="lr">{html.escape(match.group(0), quote=False)}</span>'

    out, buf = [], []

    def flush():
        if buf:
            out.append(f'<span class="lr">{html.escape(" ".join(buf), quote=False)}</span>')
            buf.clear()

    for tok in str(text).split(" "):
        plain = tok.strip()
        if plain and LATIN_LETTER.search(plain) and not ARABIC_LETTER.search(plain):
            buf.append(plain)
            continue
        flush()
        piece = html.escape(tok, quote=False)
        piece = LATIN_RUN.sub(wrap_run, piece)
        out.append(piece)
    flush()
    return " ".join(out)


e = lambda s: html.escape(str(s), quote=False)


def page(inner: str, folio: int | None = None, runhead: str = "", runhead_ar: bool = False,
         unitno: str = "", side: str = "odd", bleed: str = "", body_class: str = "") -> str:
    cls = f"page {side} {body_class}".strip()
    furniture = ""
    if runhead:
        furniture += f'<div class="runhead {"ar-h" if runhead_ar else "lat"}">{bi(runhead) if runhead_ar else e(runhead)}</div>'
    if folio is not None:
        extra = f'<span class="unitno">{e(unitno)}</span>' if unitno else ""
        furniture += f'<div class="folio">{folio}{extra}</div>'
    return (f'<section class="{cls}">{bleed}<div class="trim">'
            f'<div class="inner">{inner}</div>{furniture}</div>{MARKS}</section>')


def apply_zoom(pages: list[str], zooms: dict) -> list[str]:
    """Shrink the type area of individual pages that would otherwise run past the
    bottom margin. A transform scales every length inside .inner, so the box is
    widened by the same factor to keep the live area on the same grid."""
    out = []
    for i, pg in enumerate(pages, 1):
        z = float(zooms.get(str(i), 1.0))
        if z != 1.0:
            # a transform keeps the live area on the same grid without the
            # clipping Chrome applies to a zoomed box (its clip region is
            # computed against the unzoomed box, which cut the start of long
            # lines on shrunk pages)
            pg = pg.replace(
                '<div class="inner">',
                f'<div class="inner" style="transform:scale({z});transform-origin:top left">',
                1)
        out.append(pg)
    return out


def measure_overflow(pdf: Path, page_mm: float = 270.0) -> list[int]:
    """Pages whose body text runs into the folio band or past the bottom margin.

    The folio and the unit number live 25mm above the trim edge, so they are
    excluded by position; any other word reaching below 697pt means the page
    overflowed its type area."""
    html = subprocess.run(["pdftotext", "-bbox-layout", str(pdf), "-"],
                          capture_output=True, text=True, check=True).stdout
    band_top = 698.0  # pt from the top: the folio band starts here
    body_limit = 697.0
    bad = []
    for i, chunk in enumerate(re.split(r"<page ", html)[1:], 1):
        words = re.findall(r'<word xMin="[\d.]+" yMin="([\d.]+)" xMax="[\d.]+" yMax="([\d.]+)"', chunk)
        body = [float(ymax) for ymin, ymax in words if float(ymin) < band_top]
        if body and max(body) > body_limit:
            bad.append(i)
    return bad


# each volume teaches its own article system: German has three genders, Dutch
# (de/het) and Swedish (en/ett) have two, so only the colours that language
# actually uses appear in the legend and in the table
ARTICLE_CLASS = {
    "de": {"der": "der", "die": "die", "das": "das"},
    "nl": {"de": "der", "het": "das"},
    "sv": {"en": "der", "ett": "das"},
}
ARTICLE_LEGEND = {
    "de": [("der", "der"), ("die", "die"), ("das", "das")],
    "nl": [("de", "der"), ("het", "das")],
    "sv": [("en", "der"), ("ett", "das")],
}
GENDER_NOTE = {
    "de": "أزرق مذكّر، أحمر مؤنّث، أخضر محايد",
    "nl": "أزرق للكلمات المشتركة (de)، أخضر للمحايد (het)",
    "sv": "أزرق للكلمات المشتركة (en)، أخضر للمحايد (ett)",
}


def article_html(w: dict, lang: str = "de") -> str:
    art = w.get("article")
    if art:
        cls = ARTICLE_CLASS.get(lang, ARTICLE_CLASS["de"]).get(art, "")
        if cls:
            return f'<span class="{cls}">{e(art)}</span> {e(w["lemma"])}'
    return e(w["lemma"])


def word_display(w: dict, lang: str = "de") -> str:
    head = f'<span class="word">{article_html(w, lang)}</span>'
    if w.get("plural"):
        head += f'<br><span class="plural">Pl. {e(w["plural"])}</span>'
    return head


import json as _json
_SUM_FILE = Path(__file__).resolve().parents[2] / "data" / "levels" / "unit_summaries.json"
try:
    UNIT_SUMMARIES = _json.loads(_SUM_FILE.read_text(encoding="utf-8"))
except Exception:
    UNIT_SUMMARIES = {}


def comparison_pairs(words, sisters, limit: int = 3):
    """Rows where German, Dutch and Swedish all differ, drawn from this unit's
    own words. Empty means the unit has nothing worth comparing, and the
    comparison box is dropped rather than filled."""
    idx = {l: {w["conceptId"]: w for w in p["vocab"]} for l, p in sisters.items()}
    rows = []
    for w in words:
        cid = w.get("conceptId")
        dew, nlw, svw = idx["de"].get(cid), idx["nl"].get(cid), idx["sv"].get(cid)
        if not (dew and nlw and svw):
            continue
        d, n, sv = dew["lemma"], nlw["lemma"], svw["lemma"]
        if len({d.lower(), n.lower(), sv.lower()}) == 3:
            rows.append((dew, nlw, svw))
        if len(rows) >= limit:
            break
    return rows


def load(lang: str, level: str) -> dict:
    return json.loads((CONTENT / lang / f"{level.lower()}.json").read_text(encoding="utf-8"))


def build(lang: str, level: str, unit_order: int, first_folio: int = 13,
          include_cover: bool = True, include_back: bool = True,
          back_folio: int = 131) -> tuple[list[str], dict]:
    pack = load(lang, level)
    sisters = {l: load(l, level) for l in ("de", "nl", "sv")}
    unit = next(u for u in pack["units"] if u["order"] == unit_order)
    lessons = sorted([l for l in pack["lessons"] if l["unitId"] == unit["id"]], key=lambda l: l["order"])
    vocab_by_id = {w["id"]: w for w in pack["vocab"]}
    sent_by_id = {s["id"]: s for s in pack["sentences"]}
    gram_by_id = {g["id"]: g for g in pack["grammar"]}
    text_by_id = {t["id"]: t for t in pack["texts"]}

    vocab_lessons = [l for l in lessons if l["type"] == "vocab"]
    word_groups = [[vocab_by_id[i] for i in l["items"] if i in vocab_by_id] for l in vocab_lessons]
    words = [w for g in word_groups for w in g]
    listen = next((l for l in lessons if l["type"] == "listening"), None)
    sentences = [sent_by_id[i] for i in listen["items"] if i in sent_by_id] if listen else []
    reading_lesson = next((l for l in lessons if l["type"] == "reading"), None)
    text = text_by_id.get(reading_lesson["textId"]) if reading_lesson else None
    grammar = gram_by_id.get(unit["grammarIds"][0]) if unit.get("grammarIds") else None
    review_lesson = next((l for l in lessons if l["type"] == "review"), None)
    review_words = [vocab_by_id[i] for i in review_lesson["items"] if i in vocab_by_id] if review_lesson else words
    review_words = review_words[:18]  # one page holds eighteen rows; the rest stay in the app
    prompt = next((w for w in pack.get("writingPrompts", [])), None)

    sister_map: dict[str, dict[str, str]] = {}
    for sl, spack in sisters.items():
        for w in spack["vocab"]:
            cid = w.get("conceptId")
            if cid:
                sister_map.setdefault(cid, {})[sl] = (f'{w["article"]} ' if w.get("article") else "") + w["lemma"]

    unit_label = f"الوحدة {unit['order']}"
    theme_ar = unit["theme"]["ar"]

    # The last unit of a level is its review and mock exam: no vocabulary of its
    # own, so it prints as two pages instead of the usual unit spread.
    if not vocab_lessons:
        pages: list[str] = []
        sample = [vocab_by_id[i] for l in lessons for i in l.get("items", []) if i in vocab_by_id][:18]
        rows = "".join(f'<tr><td class="cb"><span class="bx"></span></td>'
                       f'<td class="w">{(w.get("article") + " ") if w.get("article") else ""}{e(w["lemma"])}</td>'
                       f'<td class="mean">{bi(w["translations"]["ar"])}</td></tr>' for w in sample)
        _rs = UNIT_SUMMARIES.get(f"{unit.get('level','')}.{unit['order']}", {})
        _rband = ('<div class="band" style="margin-top:6mm">' + MOTIF +
                  '<div class="txt"><h3 class="ar-h">الوحدة في سطر</h3>'
                  f'<p class="lat" style="margin:0;font-size:10pt">{e(_rs.get(lang, ""))}</p>'
                  f'<p class="ar" style="margin:1mm 0 0">{bi(_rs.get("ar", ""))}</p></div></div>') if _rs else ""
        open_pg = f"""
<div class="kicker">{e(unit_label)} · مراجعة وامتحان</div>
<h1 class="ar-h">{bi(theme_ar)}</h1>
<div class="rule teal"></div>
{_rband}
<div class="two-col">
  <div>
    <h2 class="ar-h">امتحان المستوى {level}</h2>
    <ul class="cando">
      <li>{bi('40 سؤال كلمات وجرامر، زي تمارين الوحدات بالظبط.')}</li>
      <li>{bi('نص قراءة قصير وعليه 5 أسئلة.')}</li>
      <li>{bi('كتابة 20 كلمة عن موضوع من مواضيع المستوى.')}</li>
      <li>{bi('مقابلة قصيرة: تعرّف نفسك وتسأل سؤالين.')}</li>
    </ul>
    <div class="box" style="margin-top:4mm">
      <h3>شرط النجاح</h3>
      <p style="margin:0">{bi('70% في التحريري و70% في المقابلة. لو جبت أقل، راجع الوحدات اللي علمت عليها في الشيك ليست وجرّب تاني بعد أسبوع.')}</p>
    </div>
  </div>
  <div>
    <div class="box grey">
      <h3>إزاي تراجع في أسبوع</h3>
      <p style="margin:0">{bi('يوم لكلمات الوحدات 1-4، يوم لـ5-8، يوم لـ9-12، ويوم لكل قاعدة جرامر على حدة. الامتحان في التطبيق بيصحح لوحده وبيقولك ضعيف في إيه.')}</p>
    </div>
    <div class="box orange" style="margin-top:4mm">
      <h3>قبل ما تقفل المستوى</h3>
      <p style="margin:0">{bi('لو عرفت تعمل التلاتة دول من غير ما تبص في الكتاب، يبقى المستوى خلص: تعرّف نفسك في خمس جمل، تحكي عن يومك، وتفهم نص قصير من غير قاموس.')}</p>
    </div>
  </div>
</div>
"""
        pages.append(page(open_pg, folio=first_folio, runhead=f"3LANG · {LANG_UP[lang]} {level}", side="odd",
                          unitno=unit_label))
        check_pg = f"""
<div class="kicker">{e(unit_label)} · قائمة المراجعة</div>
<h1 class="ar-h">علّم على اللي مش متأكد منه</h1>
<div class="rule teal"></div>
<table class="check">{rows}</table>
<div class="box" style="margin-top:5mm">
  <h3>آخر خطوة</h3>
  <p style="margin:0">{bi('كل كلمة عليها علامة، ارجع لصفحتها في الكتاب واقرا الجملة بتاعتها. الكلمات اللي من غير علامة هي رصيدك اللي هتكمّل بيه للمستوى اللي بعده.')}</p>
</div>
"""
        pages.append(page(check_pg, folio=first_folio + 1, runhead=theme_ar, runhead_ar=True, side="even",
                          unitno=unit_label))
        return pages, {"unit_folio": first_folio, "lesson_pages": {}, "word_pages": {},
                       "last_folio": first_folio + 1}

    P = {}  # page number -> lesson

    # ---------- 1. cover ----------
    total_words = sum(len(json.loads((CONTENT / lang / f"{l}.json").read_text(encoding="utf-8"))["vocab"])
                      for l in ("a0", "a1", "a2", "b1", "b2", "c1"))
    cover = f"""
<div class="cover-badge">CEFR A1 &nbsp;·&nbsp; BAND 1</div>
<div class="cover-wordmark">3<span>LANG</span></div>
<div class="cover-kicker">كتاب الطالب · المستوى A1</div>
<div class="cover-title">الألمانية</div>
<div class="cover-bar"></div>
<div class="cover-latin">Deutsch · Band 1</div>
<div class="cover-sub">من الصفر لحد A1: كلمات وجرامر واستماع وقراءة وكتابة، والشرح كله بالعربي</div>
{COVER_MOTIF}
<div class="cover-level">A1</div>
<div class="cover-foot">
12 وحدة · {len(pack['vocab'])} كلمة · {len(pack['sentences'])} جملة · {len(pack['grammar'])} نقطة جرامر ·
{len(pack['texts'])} نصوص قراءة<br>
<span class="lat" style="color:#8FC7C1;font-size:7pt;letter-spacing:0.1em">3LANG.APP</span>
</div>
"""
    pages: list[str] = []
    if include_cover:
        pages.append(page(cover, side="odd", body_class="cover",
                          bleed='<div class="bleedbg"></div>'))

    # ---------- 2. unit opener (12) ----------
    # lesson folios are absolute: the unit opener sits on first_folio, so its
    # lessons start one page later. A hardcoded 14 made every unit's own lesson
    # index and the glossary index point at the first unit's pages.
    lesson_pages, pg = {}, first_folio + 1
    for l in lessons:
        lesson_pages[l["id"]] = pg
        pg += 2 if l["type"] == "grammar" else 1
    # The table of contents groups consecutive vocabulary lessons into one row.
    # A big unit has eight or nine of them, and listing each one pushed the
    # opener past the page, which is how the comparison box used to disappear.
    toc_rows, _i = "", 0
    while _i < len(lessons):
        _l = lessons[_i]
        if _l["type"] == "vocab":
            _j = _i
            while _j + 1 < len(lessons) and lessons[_j + 1]["type"] == "vocab":
                _j += 1
            _first, _last = lesson_pages[lessons[_i]["id"]], lesson_pages[lessons[_j]["id"]]
            _label = f'{UNIT_WORD[lang]} {_i + 1}–{_j + 1}' if _j > _i else f'{UNIT_WORD[lang]} {_i + 1}'
            _pages = f'{_first}–{_last}' if _last != _first else f'{_first}'
            toc_rows += (f'<tr><td class="t-title">{bi(_label)}</td>'
                         f'<td class="t-type">{e(TYPE_AR.get("vocab", "vocab"))}</td>'
                         f'<td class="t-page">{_pages}</td></tr>')
            _i = _j + 1
            continue
        toc_rows += (f'<tr><td class="t-title">{bi(_l["title"]["ar"])}</td>'
                     f'<td class="t-type">{e(TYPE_AR.get(_l["type"], _l["type"]))}</td>'
                     f'<td class="t-page">{lesson_pages[_l["id"]]}</td></tr>')
        _i += 1
    goals = "".join(f"<li>{bi(g['ar'])}</li>" for g in unit.get("goals", []))
    gram_title = bi(grammar["title"]["ar"]) if grammar else ""
    note_title = 'ملاحظة'
    note_body = ('الكلمات اللي معاها أداة تعريف اتكتبت بالأداة بتاعتها، والجمع جنبها. '
                 'اللي مش معاها أداة يبقى مش اسم (فعل أو صفة أو تعبير)، وده اللي بيخليه يتصرف '
                 'بطريقة مختلفة في الجملة.')
    _pairs = comparison_pairs(words, sisters)
    if _pairs:
        _rows = "".join(
            f'<tr><td class="lat">{article_html(d, "de")}</td>'
            f'<td class="lat">{article_html(n, "nl")}</td>'
            f'<td class="lat">{article_html(sv, "sv")}</td></tr>'
            for d, n, sv in _pairs)
        cmp_box = ('<div class="box" style="margin-top:4mm"><h3>عمود المقارنة</h3>'
                   '<table style="width:100%;border-collapse:collapse;font-size:8.6pt">'
                   f'<tr><th style="text-align:left">DEUTSCH</th><th style="text-align:left">NEDERLANDS</th>'
                   f'<th style="text-align:left">SVENSKA</th></tr>{_rows}</table></div>')
    else:
        cmp_box = ""
    _s = UNIT_SUMMARIES.get(f"{unit.get('level','')}.{unit['order']}", {})
    if _s:
        unit_band = ('<div class="band" style="margin-top:7mm">' + MOTIF +
                     '<div class="txt"><h3 class="ar-h">الوحدة في سطر</h3>'
                     f'<p class="lat" style="margin:0;font-size:10pt">{e(_s.get(lang, ""))}</p>'
                     f'<p class="ar" style="margin:1mm 0 0">{bi(_s.get("ar", ""))}</p></div></div>')
    else:
        unit_band = ""
    opener = f"""
<div class="kicker">{e(unit_label)}</div>
<h1 class="ar-h">{bi(theme_ar)}</h1>
<div class="kicker-lat" style="margin-bottom:1mm">{UNIT_WORD[lang]} {unit['order']} · {e(unit['theme'].get(lang) or unit['theme']['en'])}</div>
<div class="rule teal"></div>
{unit_band}
<div class="two-col">
  <div>
    <h2 class="ar-h">في نهاية الوحدة هتقدر</h2>
    <ul class="goal-list">{goals}</ul>
    <div class="box" style="margin-top:4mm">
      <h3>نقطة الجرامر</h3>
      <p class="ar" style="margin:0">{gram_title}</p>
    </div>
    <div class="box orange">
      <h3>إزاي تدرس الوحدة؟</h3>
      <ol>
        <li>اقرا الكلمات بصوت عالي، ولاحظ أداة التعريف والجمع.</li>
        <li>حل تمارين الجرامر بالقلم قبل ما ترجع للشرح تاني.</li>
        <li>اسمع جمل الوحدة مرتين: مرة وانت بتقرا، ومرة إملاء.</li>
        <li>اقرا النص من غير قاموس، وبعدين راجع الكلمات الجديدة.</li>
      </ol>
    </div>
  </div>
  <div>
    <h2 class="ar-h">محتويات الوحدة</h2>
    <table class="toc">{toc_rows}</table>
    <div class="statgrid">
      <div class="stat"><div class="n">{len(words)}</div><div class="l">كلمة جديدة</div></div>
      <div class="stat"><div class="n">{len(sentences)}</div><div class="l">جملة استماع</div></div>
      <div class="stat"><div class="n">{1 if text else 0}</div><div class="l">نص قراءة</div></div>
    </div>
    <div class="box" style="margin-top:4mm"><h3>{note_title}</h3><p style="margin:0">{bi(note_body)}</p></div>
    {cmp_box}
  </div>
</div>
"""
    pages.append(page(opener, folio=first_folio, runhead=f"3LANG · {LANG_UP[lang]} {level}", side="odd", unitno=unit_label))

    # ---------- 3-4. vocabulary ----------
    legend = ('<div style="margin-bottom:2.5mm">'
              f'<span class="ar-s" style="color:#6E7B78">الألوان دي بتفضل معاك في الكتاب كله: '
              f'{GENDER_NOTE[lang]} &nbsp;</span>'
              '<span class="lat" style="font-size:8.4pt">'
              + ' · '.join(f'<span class="{cls}">{e(art)}</span>' for art, cls in ARTICLE_LEGEND[lang])
              + '</span></div>')

    def vocab_table(rows, start):
        # the target column and the sister column both follow the volume's
        # language, otherwise the Dutch and Swedish books label their own words
        # "German" and repeat them in the sister column
        others = [x for x in ("de", "nl", "sv") if x != lang]
        sister_head = {"de": "بالهولندي والسويدي", "nl": "بالألماني والسويدي",
                       "sv": "بالألماني والهولندي"}[lang]
        out = ['<table class="vt"><tr><th style="width:9mm"></th>'
               f'<th style="width:50mm">{TARGET_AR[lang]}</th>'
               '<th style="width:42mm">العربية</th><th style="width:13mm">النوع</th>'
               f'<th>{sister_head}</th></tr>']
        for n, w in enumerate(rows, start):
            sib = sister_map.get(w.get("conceptId") or "", {})
            sis = "<br>".join(f'{x.upper()} {e(sib.get(x, "—"))}' for x in others)
            out.append(f'<tr><td class="num">{n}</td><td>{word_display(w, lang)}</td>'
                       f'<td class="mean">{bi(w["translations"]["ar"])}</td>'
                       f'<td class="pos">{e(POS_AR.get(w["pos"], w["pos"]))}</td>'
                       f'<td class="sister">{sis}</td></tr>')
        out.append("</table>")
        return "".join(out)

    contrast = json.loads((CONTENT / "contrast.json").read_text(encoding="utf-8"))
    ff = next((x for x in contrast["entries"] if x.get("level") == level and x["kind"] == "false_friend"
               and "de" in x.get("forms", {})), None)

    for gi, group in enumerate(word_groups):
        folio = first_folio + 1 + gi
        title = bi(vocab_lessons[gi]["title"]["ar"])
        n_title = vocab_lessons[gi]["title"]["en"]
        extra = ""
        if gi == 0 and ff and len(group) <= 16:
            forms = " · ".join(f"{k.upper()} {v}" for k, v in ff["forms"].items())
            extra = (f'<div class="box orange" style="margin-top:2.5mm;padding:2.6mm 3.6mm"><h3>مصيدة بين اللغات</h3>'
                     f'<p class="lat" style="font-size:8pt;color:#8a5a1e;margin-bottom:1.5mm">{e(forms)}</p>'
                     f'<p style="margin:0;font-size:8.8pt;line-height:1.5">{bi(ff["note"]["ar"])}</p></div>')
        # a long list fills the type area on its own, so the tip box only goes on
        # the shorter lists rather than pushing the table into the folio
        note_html = ""
        body = f"""
<div class="kicker">كلمات الوحدة · {gi + 1}</div>
<h1 class="ar-h">{title}</h1>
<div class="kicker-lat" style="margin-bottom:2.5mm">{VOCAB_KICKER[lang][0]} {gi + 1} · {len(group)} {VOCAB_KICKER[lang][1]}</div>
{legend}
{vocab_table(group, sum(len(g) for g in word_groups[:gi]) + 1)}
{note_html}
{extra}
"""
        pages.append(page(body, folio=folio, runhead=theme_ar, runhead_ar=True,
                          unitno=unit_label, side="odd" if folio % 2 else "even"))

    # ---------- 5. grammar (15) ----------
    gram_body = ""
    if grammar:
        paras = [p for p in grammar["explanation"]["ar"].split("\n\n") if p.strip()]
        body_paras = "".join(f'<p class="ar">{bi(p)}</p>' for p in paras[:2])
        note = " ".join(paras[2:]) if len(paras) > 2 else ""
        tbl = grammar.get("table") or {}
        conj = ""
        if tbl:
            head = "".join(f"<th>{e(h)}</th>" for h in tbl["headers"])
            rows = "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in tbl["rows"])
            conj = f'<table class="conj"><tr>{head}</tr>{rows}</table>'
        examples = ""
        for sid in grammar.get("exampleSentenceIds", [])[:3]:
            s = sent_by_id.get(sid)
            if s:
                examples += (f'<div class="sentrow"><span class="sn">-</span>'
                             f'<span class="de">{e(s["text"])}</span>'
                             f'<span class="mean">{bi(s["translations"]["ar"])}</span></div>')
        gram_body = f"""
<div class="kicker">جرامر الوحدة</div>
<h1 class="ar-h">{bi(grammar['title']['ar'])}</h1>
<div class="kicker-lat" style="margin-bottom:3mm">{e(grammar['title']['en'])}</div>
{body_paras}
<div style="margin-top:3mm">{conj}</div>
<div class="box" style="margin-top:4mm"><h3>تذكّر</h3><p style="margin:0">{bi(note)}</p></div>
<h2 class="ar-h" style="margin-top:4mm">أمثلة من الوحدة</h2>
{examples}
<div class="box grey" style="margin-top:5mm">
  <h3>الجدول ده هيخدمك للآخر</h3>
  <p style="margin:0">{bi('كل فعل جديد هتقابله في الكتاب هيتصرف بنفس الطريقة: النهاية بتتغير حسب الشخص. '
                        'فاحفظ نهايات المضارع مرة واحدة، واستخدمها مع كل فعل جاي.')}</p>
</div>
"""
    pages.append(page(gram_body, folio=first_folio + 1 + len(word_groups), runhead=theme_ar, runhead_ar=True,
                      unitno=unit_label, side="even"))

    # ---------- 6. practice (16) ----------
    unit_ex = [x for x in pack.get("exercises", []) if x.get("unitId") == unit["id"]]
    ex_items = [x for x in unit_ex if x["type"] != "cloze"] or (grammar.get("exercises", []) if grammar else [])
    cloze_items = [x for x in unit_ex if x["type"] == "cloze"]
    ex = "".join(f'<div><span class="no">{i}</span>{e(item["prompt"])}'
                 f'<span style="color:#c9d3d0"> ______________</span></div>'
                 for i, item in enumerate(ex_items, 1))
    practice = f"""
<div class="kicker">تمارين الوحدة</div>
<h1 class="ar-h">جرّب بنفسك</h1>
<div class="kicker-lat" style="margin-bottom:3mm">{EX_LABEL[lang][0]} · {len(ex_items)} {EX_LABEL[lang][1]}</div>
<p class="ar-s lead" style="margin-bottom:3mm">كمّل الفراغ بالتصريف الصح. حلّها بالقلم الأول، وبعدين
راجع الإجابات في مفاتيح الإجابات في آخر الكتاب. التمارين دي نفسها موجودة في التطبيق وبتتصحح لوحدها.</p>
<div class="ex">{ex}</div>
<div class="box grey" style="margin-top:5mm">
  <h3>قاعدة الشغل</h3>
  <p style="margin:0">{bi('التمرين اللي بتغلط فيه أكتر من مرة، اكتب الجملة بتاعته كاملة في الكشكول. '
                        'الجملة اللي بتكتبها بإيدك بتثبت أكتر من اللي بتقراها عشر مرات.')}</p>
</div>
<div class="box" style="margin-top:4mm">
  <h3>تمرين إضافي</h3>
  <p style="margin:0">{bi('خد ست كلمات من الوحدة واكتب بيهم ست جمل عن نفسك، كل جملة فيها فعل من '
                        'الأفعال اللي اتعلمتها فوق. ده تمرين الكتابة بتاع الوحدة.')}</p>
</div>
<h2 class="ar-h" style="margin-top:5mm">مساحة الحل</h2>
{''.join('<div class="dict"></div>' for _ in range(6))}
"""
    pages.append(page(practice, folio=first_folio + 2 + len(word_groups), runhead=f"3LANG · {LANG_UP[lang]} {level}",
                      side="odd", unitno=unit_label))

    # ---------- 6b. practice from the unit's own sentences ----------
    if cloze_items:
        cz = "".join(f'<div><span class="no">{i}</span>{e(x["prompt"])}</div>'
                     for i, x in enumerate(cloze_items, 1))
        practice2 = f"""
<div class="kicker">تمارين الوحدة · 2</div>
<h1 class="ar-h">كمّل الجملة</h1>
<div class="kicker-lat" style="margin-bottom:3mm">{CLOZE_LABEL[lang][0]} · {len(cloze_items)} {CLOZE_LABEL[lang][1]}</div>
<p class="ar-s lead" style="margin-bottom:4mm">{bi('الجمل دي من الوحدة نفسها. كمّل الكلمة الناقصة من غير ما ترجع للصفحة اللي فاتت، وبعدين صحّح من مفاتيح الإجابات.')}</p>
<div class="ex">{cz}</div>
<div class="box" style="margin-top:5mm">
  <h3>إزاي تصحح نفسك</h3>
  <p style="margin:0">{bi('لو غلطت في كلمة، ارجع لصفحة الكلمة في الكتاب واكتب الجملة كاملة. التكرار في نفس الجملة هو اللي بيثبّت.')}</p>
</div>
<h2 class="ar-h" style="margin-top:5mm">مساحة الحل</h2>
{''.join('<div class="dict"></div>' for _ in range(4))}
"""
        pages.append(page(practice2, folio=first_folio + 3 + len(word_groups),
                          runhead=theme_ar, runhead_ar=True, side="even", unitno=unit_label))

    # ---------- 7. listening (17) ----------
    sent_rows = "".join(f'<div class="sentrow"><span class="sn">{i}</span>'
                        f'<span class="de">{e(s["text"])}</span>'
                        f'<span class="mean">{bi(s["translations"]["ar"])}</span></div>'
                        for i, s in enumerate(sentences, 1))
    listening = f"""
<div class="kicker">استماع وإملاء</div>
<h1 class="ar-h">اسمع واكتب</h1>
<div class="kicker-lat" style="margin-bottom:3mm">{LISTEN_LABEL[lang][0]} · {len(sentences)} {LISTEN_LABEL[lang][1]}</div>
<p class="ar-s lead" style="margin-bottom:3mm">الجمل دي موجودة بالصوت في التطبيق. اسمع الجملة مرة كاملة،
وبعدين مرة تانية واكتب اللي سمعته على السطر اللي تحتها. صحّح من الجدول اللي جنبك بعد ما تخلص كله،
مش جملة بجملة.</p>
{sent_rows}
<div class="box orange" style="margin-top:4mm">
  <h3>الإملاء</h3>
  <p style="margin:0">{bi('اكتب تلات جمل من دول من غير ما تبص. لو غلطت في حرف، اكتب الجملة تاني. '
                        'الهدف مش الإملاء الصح، الهدف إن ودنك تتعود على شكل الجملة.')}</p>
</div>
<div class="dict"></div><div class="dict"></div><div class="dict"></div>
"""
    pages.append(page(listening, folio=first_folio + 4 + len(word_groups), runhead=theme_ar, runhead_ar=True,
                      unitno=unit_label, side="even"))

    # ---------- 8. reading (18) ----------
    read_body = ""
    if text:
        de_text = "".join(f'<div class="p">{e(p)}</div>' for p in text["body"].split("\n") if p.strip())
        chips = ""
        for gid in text.get("glossary", []):
            w = vocab_by_id.get(gid)
            if w:
                chips += (f'<div class="chip"><b>{(w.get("article") + " ") if w.get("article") else ""}'
                          f'{e(w["lemma"])}</b> — {bi(w["translations"]["ar"])}</div>')
        qs = ""
        for i, q in enumerate(text.get("questions", [])[:3], 1):
            opts = " &nbsp; ".join(f'<span style="color:#8a9693">({chr(96 + j)})</span> {e(o)}'
                                   for j, o in enumerate(q["options"], 1))
            qs += (f'<div class="q"><div class="qq"><span class="qn">{i}</span>{e(q["question"])}</div>'
                   f'<div class="opts">{opts}</div></div>')
        write_box = ""
        if prompt:
            write_box = (f'<div class="box orange"><h3>اكتب</h3><p style="margin:0">'
                         f'{bi(prompt["prompt"]["ar"])} <span class="small">'
                         f'({prompt.get("minWords", 15)}+ كلمة)</span></p></div>')
        read_body = f"""
<div class="kicker">قراءة الوحدة</div>
<h1 class="ar-h">{bi(reading_lesson['title']['ar'].split(':', 1)[-1].strip())}</h1>
<div class="kicker-lat" style="margin-bottom:3mm">{e(text['title'])} · {len(text['body'].split())} {WORDS_LABEL[lang]}</div>
<div class="rule"></div>
<div class="textde">{de_text}</div>
<h2 class="ar-h" style="margin-top:4.5mm">كلمات النص</h2>
<div class="chips">{chips}</div>
<h2 class="ar-h" style="margin-top:5mm">أسئلة</h2>
{qs}
{write_box}
<div class="box grey" style="margin-top:3mm">
  <h3>الترجمة — بعد ما تجاوب</h3>
  <p style="margin:0">{bi(text['translation']['ar'])}</p>
</div>
"""
    if not text:
        read_body = ('<div class="kicker">قراءة الوحدة</div><h1 class="ar-h">مساحة حرة</h1>'
                     '<div class="kicker-lat" style="margin-bottom:4mm">NOTIZEN</div>'
                     '<div class="rule"></div>' + '<div class="dict"></div>' * 18)
    pages.append(page(read_body, folio=first_folio + 5 + len(word_groups), runhead=f"3LANG · {LANG_UP[lang]} {level}",
                      side="odd", unitno=unit_label))

    # ---------- 9. review (19) ----------
    cando = "".join(f"<li>{bi(g['ar'])}</li>" for g in unit.get("goals", []))
    cells = [(f'{(w.get("article") + " ") if w.get("article") else ""}{e(w["lemma"])}',
              bi(w["translations"]["ar"])) for w in review_words]
    rows_html, per_row = [], 2
    for i in range(0, len(cells), per_row):
        chunk = cells[i:i + per_row]
        while len(chunk) < per_row:
            chunk.append(("", ""))
        tr = "".join(f'<td class="cb"><span class="bx"></span></td><td class="w">{w}</td><td class="mean">{m}</td>'
                     for w, m in chunk)
        rows_html.append(f"<tr>{tr}</tr>")
    check_table = '<table class="check">' + "".join(rows_html) + "</table>"
    review = f"""
<div class="kicker">مراجعة الوحدة</div>
<h1 class="ar-h">قيس نفسك</h1>
<div class="kicker-lat" style="margin-bottom:4mm">WIEDERHOLUNG · SELBSTCHECK</div>
<div class="two-col" style="gap:5mm">
  <div style="flex:1 1 0;min-width:0">
    <h2 class="ar-h">هتعرف تعمل إيه دلوقتي؟</h2>
    <ul class="cando">{cando}</ul>
  </div>
  <div style="flex:1 1 0;min-width:0">
    <div class="box" style="margin-bottom:3mm">
      <h3>علامة الإنجاز</h3>
      <p style="margin:0">{bi('لو عرفت تعمل التلاتة دول من غير ما تبص في الكتاب، يبقى الوحدة خلصت: عرّف نفسك في تلات جمل، اسأل حد سؤالين، ورد على تحية بتحية مناسبة.')}</p>
    </div>
    <div class="box orange" style="margin-bottom:0">
      <h3>قبل ما تطلع للوحدة اللي بعدها</h3>
      <p style="margin:0">{bi('حل امتحان الوحدة القصير في التطبيق. لو جبت أقل من 70%، راجع الكلمات اللي علمت عليها ')}<span class="bx"></span>{bi(' وبعدين جرّب تاني.')}</p>
    </div>
  </div>
</div>
<h2 class="ar-h" style="margin-top:6mm">كلمات الوحدة — علّم على اللي مش متأكد منه</h2>
{check_table}
"""
    pages.append(page(review, folio=first_folio + 6 + len(word_groups), runhead=theme_ar, runhead_ar=True,
                      unitno=unit_label, side="even"))

    # ---------- 10. back matter ----------
    answers = ""
    if grammar:
        answers = "".join(f'<span><i>{i}</i> {e(x["answer"])}</span>'
                          for i, x in enumerate(ex_items, 1))
    ranswers = ""
    if text:
        ranswers = "".join(f'<span><i>{i}</i> {e(q["options"][q["answer"]])}</span>'
                           for i, q in enumerate(text.get("questions", []), 1))
    # each word points at the vocabulary page it is actually printed on, not at
    # the unit's first one: the glossary index was sending every word of a unit
    # to the same page
    word_page_of = {}
    for gi, group in enumerate(word_groups):
        pg = lesson_pages.get(vocab_lessons[gi]["id"], first_folio + 1 + gi)
        for w in group:
            word_page_of[w["id"]] = pg
    idx = ""
    for w in words[:8]:
        idx += (f'<tr><td class="p">{word_page_of.get(w["id"], first_folio)}</td>'
                f'<td class="w">{(w.get("article") + " ") if w.get("article") else ""}{e(w["lemma"])}</td>'
                f'<td class="mean">{bi(w["translations"]["ar"])}</td></tr>')
    back = f"""
<div class="kicker">ملاحق</div>
<h1 class="ar-h">مفاتيح الإجابات والفهرس</h1>
<div class="kicker-lat" style="margin-bottom:4mm">ANSWER KEY · INDEX · COLOPHON</div>
<div class="two-col">
  <div>
    <h2 class="ar-h">تمارين الوحدة {unit['order']}</h2>
    <div class="answers">{answers}</div>
    <h2 class="ar-h" style="margin-top:4mm">أسئلة القراءة</h2>
    <div class="answers">{ranswers}</div>
    <div class="box" style="margin-top:5mm">
      <h3>الكتاب والتطبيق من نفس المصدر</h3>
      <p style="margin:0">{bi('نفس ملفات المحتوى اللي التطبيق بيقراها هي اللي بتطبع الكتاب. أي تصحيح في '
                            'كلمة أو جملة بيظهر في الاتنين في نفس الإصدار، ومفيش نسختين من الحقيقة.')}</p>
    </div>
  </div>
  <div>
    <h2 class="ar-h">كشاف الكلمات (نموذج)</h2>
    <table class="idx">{idx}</table>
    <div class="colophon" style="margin-top:6mm">
      <b>بيانات الطبعة</b><br>
      {bi('الطبعة الأولى · 2026 · 3Lang · المقاس 176 × 250 مم (B5) · هوامش داخلية 20 مم وخارجية 15 مم · نزيف 3 مم')}<br>
      {bi('خطوط: Noto Naskh Arabic للعربي وNoto Serif وNimbus Sans للاتيني (رخصة OFL)')}<br>
      {bi('المحتوى: 3Lang original content · رخصة CC BY-SA 4.0')}<br>
      {bi('الردمك: يُضاف عند الطبع · ورق داخلي 90 جم غير مطلي · غلاف 300 جم')}
    </div>
  </div>
</div>
"""
    if include_back:
        pages.append(page(back, folio=back_folio, runhead=f"3LANG · {LANG_UP[lang]} {level}", side="even"))

    meta = {"unit_folio": first_folio, "lesson_pages": lesson_pages,
            "word_pages": word_page_of,
            "last_folio": first_folio + 6 + len(word_groups)}

    return pages, meta


SOUND_ROWS = {
    "de": [("a, e, i, o, u", "فتحة قصيرة زي الكلمات المصرية: Mann, Bett"), ("ä, ö, ü", "بين الفتحة والكسرة، مع تدوير الشفتين في ö وü"),
           ("ei", "آي: mein, eins"), ("ie", "إي طويلة: Liebe, sie"), ("eu, äu", "أوي: neu, Häuser"),
           ("ch", "خفيـفة من الحلق: ich, Buch"), ("sch", "ش: Schule"), ("sp-, st-", "شپ، شت في أول الكلمة: Sport, Stadt"),
           ("v", "ف: Vater"), ("w", "ڤ: Wasser"), ("z", "تس: Zeit"), ("ß", "س قوية: heißen")],
    "nl": [("a, e, i, o, u", "قصيرة وواضحة"), ("aa, ee, oo, uu", "طويلة: naam, been"), ("ij, ei", "آي: zijn, mijn"),
           ("ui", "أوي مع تدوير الشفتين: huis"), ("ou, au", "آو: nou"), ("g, ch", "خ من الحلق: goed, nacht"),
           ("sch", "سخ: school"), ("v", "ف: van"), ("w", "ڤ: water"), ("z", "ز: zes"), ("j", "ي: ja")],
    "sv": [("a, e, i, o, u, y", "y بين الياء والضمة مع تدوير الشفتين"), ("å", "أو: år"), ("ä", "إيه: här"), ("ö", "أوي: öl"),
           ("sj, skj, stj", "ش: sjuk"), ("tj, k (before e/i)", "ش خفيفة: tjugo, kilo"), ("j, gj, hj, lj", "ي: ja"),
           ("g (before e/i)", "ي: gift"), ("sk (before e/i)", "ش: sked"), ("z", "س: zebra"), ("w", "ڤ: webb")],
}
LEVEL_MAP = [("A0", "الأصوات والحروف", "60", "300"), ("A1", "من الصفر للتعامل اليومي", "100", "650"),
             ("A2", "الحياة اليومية والعمل البسيط", "100", "1300"), ("B1", "الكلام الحر والمواقف المركبة", "180", "2400"),
             ("B2", "الطلاقة والنقاش", "160", "3400"), ("C1", "اللغة الأكاديمية والمهنية", "200", "4400")]


def assemble(pages: list[str], lang: str, level: str, title: str) -> str:
    return f"""<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>{e(title)}</title>
<style>{CSS}</style></head><body>
{"".join(pages)}
</body></html>"""


def front_pages(lang: str, level: str, pack: dict, unit_folios: list[tuple[dict, int, dict]]) -> list[str]:
    """Twelve front-matter pages, folios 1-12, so unit 1 opens on folio 13 (recto)."""
    la = LANG_AR[lang]
    lat = {"de": "Deutsch", "nl": "Nederlands", "sv": "Svenska"}[lang]
    band = {"A0": 0, "A1": 1, "A2": 2, "B1": 3, "B2": 4, "C1": 5}[level]
    nwords = len(pack["vocab"])
    out = []
    half = f"""
<div class="cover-badge">CEFR {level}</div>
<div class="cover-wordmark" style="font-size:34pt;margin-top:40mm;color:#2A7B76">3<span>LANG</span></div>
<div class="cover-kicker" style="margin-top:6mm">{la} · كتاب الطالب · {level}</div>
"""
    out.append(page(half, folio=1, side="odd"))
    title = f"""
<div class="kicker">كتاب الطالب</div>
<h1 class="ar-h" style="font-size:26pt;margin-top:4mm">{la}</h1>
<div class="rule teal" style="margin:4mm 0"></div>
<div class="kicker-lat" style="font-size:11pt">{lat} · Band {band}</div>
<p class="ar" style="margin-top:6mm;font-size:11pt">{bi(f'المستوى {level} · {len(pack["units"])} وحدة · {nwords} كلمة · الشرح كله بالعربي')}</p>
<div style="margin-top:60mm" class="lat" style="color:#2A7B76">3LANG.APP</div>
"""
    out.append(page(title, folio=2, side="even"))
    book = pack.get("level", {}).get("book", {})
    imprint = f"""
<div class="kicker">بيانات الطبعة</div>
<h1 class="ar-h">حقوق الطبعة</h1>
<div class="rule teal"></div>
<div class="colophon" style="text-align:right;font-size:9.5pt;line-height:1.9">
{bi(f'3Lang · {la} · المستوى {level} · {book.get("edition", "الطبعة الأولى 2026")}')}<br>
{bi('المقاس 176 × 250 مم (B5) · هوامش داخلية 20 مم وخارجية 15 مم · نزيف 3 مم')}<br>
{bi('خطوط: Noto Naskh Arabic للعربي، Noto Serif وLiberation Sans للاتيني (رخصة OFL)')}<br>
{bi(f'المحتوى: 3Lang original content · رخصة {book.get("license", "CC BY-SA 4.0")}')}<br>
{bi(f'الردمك: {book.get("isbn") or "يُضاف عند الطبع"}')}<br>
{bi('الطبعة الأولى · ' + str(book.get("printDate") or "2026"))}
</div>
<div class="box" style="margin-top:8mm">
  <h3>الكتاب والتطبيق من نفس المصدر</h3>
  <p style="margin:0">{bi('نفس ملفات المحتوى اللي التطبيق بيقراها هي اللي بتطبع الكتاب، فأي تصحيح بيظهر في الاتنين في نفس الإصدار.')}</p>
</div>
"""
    out.append(page(imprint, folio=3, side="odd"))
    howto = f"""
<div class="kicker">قبل ما تبدأ</div>
<h1 class="ar-h">إزاي تستخدم الكتاب</h1>
<div class="rule teal"></div>
<div class="two-col">
  <div>
    <h2 class="ar-h">دورة الوحدة</h2>
    <ol class="cando">
      <li>{bi('افتح صفحة الوحدة واقرا "في نهاية الوحدة هتقدر" عشان تعرف هدفك قبل أي حاجة.')}</li>
      <li>{bi('الكلمات على صفحتين أو تلاتة، وكل كلمة معاها أداة التعريف والجمع والمقابل بالهولندي والسويدي.')}</li>
      <li>{bi('الجرامر: اقرا الجدول، بعدين حل التمارين بالقلم قبل ما ترجع للشرح.')}</li>
      <li>{bi('استماع وإملاء: اسمع من التطبيق مرة وانت بتقرا، ومرة إملاء من غير ما تبص.')}</li>
      <li>{bi('قراءة: اقرا النص من غير قاموس، بعدين راجع الكلمات الجديدة وجاوب الأسئلة.')}</li>
      <li>{bi('اكتب المطلوب في مساحة الحل، وبعدين راجع نفسك في صفحة المراجعة.')}</li>
    </ol>
  </div>
  <div>
    <div class="box">
      <h3>رموز الكتاب</h3>
      <p style="margin:0">{bi('علامة الإنجاز: تلات حاجات لو عملتهم يبقى الوحدة خلصت.')}<br>
      {bi('مصيدة بين اللغات: كلمة بتتشابه بين اللغات ومعناها مختلف.')}<br>
      {bi('مساحة الحل: مكان الكتابة، والتمارين اللي جانبها بتحل في الكتاب نفسه.')}</p>
    </div>
    <div class="box orange" style="margin-top:4mm">
      <h3>الترتيب مش اختياري</h3>
      <p style="margin:0">{bi('الكلمات بتتبني بالتكرار: كل كلمة بترجع تاني في الوحدة اللي بعدها وفي المراجعة، فالترتيب ده هو اللي بيخلّي الحفظ يثبت.')}</p>
    </div>
  </div>
</div>
"""
    out.append(page(howto, folio=4, side="even"))
    rows = "".join(
        f'<tr><td class="t-page">{lv}</td><td class="t-title">{bi(t)}</td>'
        f'<td class="t-type">{bi(h + " ساعة")}</td><td class="t-type">{bi("≈ " + w + " كلمة")}</td></tr>'
        for lv, t, h, w in LEVEL_MAP)
    lvmap = f"""
<div class="kicker">خريطة المنهج</div>
<h1 class="ar-h">من A0 لـ C1</h1>
<div class="rule teal"></div>
<p class="ar">{bi('المنهج مبني على إطار CEFR الأوروبي، وكل مستوى كتاب لوحده. الأرقام دي ساعات الدراسة الموجّهة وحجم الكلمات التراكمي اللي المستوى بيوصله.')}</p>
<table class="toc" style="margin-top:5mm">{rows}</table>
<div class="box" style="margin-top:6mm">
  <h3>الكتاب اللي في إيدك</h3>
  <p style="margin:0">{bi(f'ده كتاب المستوى {level}. لو دي أول مرة تدرس {la}، ابدأ بكتاب A0 (الأصوات والحروف) قبل ده.')}</p>
</div>
"""
    out.append(page(lvmap, folio=5, side="odd"))
    snd = "".join(f'<tr><td class="t-page">{e(a)}</td><td class="t-title">{bi(b)}</td></tr>' for a, b in SOUND_ROWS[lang])
    sounds = f"""
<div class="kicker">الأصوات</div>
<h1 class="ar-h">نطق {la}</h1>
<div class="rule teal"></div>
<p class="ar">{bi('دي أهم الفروق بين الحروف اللاتينية ونطقها في ' + la + '. راجعها مرة واحدة قبل الوحدة الأولى، وارجع لها وقت الحاجة.')}</p>
<table class="toc" style="margin-top:5mm">{snd}</table>
"""
    out.append(page(sounds, folio=6, side="even"))
    # contents over two pages
    chunks = [unit_folios[: len(unit_folios) // 2 + len(unit_folios) % 2], unit_folios[len(unit_folios) // 2 + len(unit_folios) % 2:]]
    for ci, chunk in enumerate(chunks):
        rows = ""
        for u, folio, meta in chunk:
            g = meta.get("grammar_title", "")
            rows += (f'<tr><td class="t-page">{folio}</td><td class="t-title">{bi(u["theme"]["ar"])}</td>'
                     f'<td class="t-type">{bi(g)}</td></tr>')
        body = f"""
<div class="kicker">المحتويات {ci + 1}</div>
<h1 class="ar-h">الوحدات</h1>
<div class="rule teal"></div>
<table class="toc" style="margin-top:5mm">{rows}</table>
"""
        out.append(page(body, folio=7 + ci, side="odd" if ci == 0 else "even"))
    plan_rows = "".join(
        f'<tr><td class="t-page">{bi("أسبوع " + str(i + 1))}</td>'
        f'<td class="t-title">{bi(f"الوحدة {i + 1}" if i < len(unit_folios) else "مراجعة عامة وامتحان المستوى")}</td>'
        f'<td class="t-type">{bi("وحدة كاملة + مراجعة" if i < len(unit_folios) else "مراجعة شاملة")}</td></tr>'
        for i in range(12))
    plan = f"""
<div class="kicker">الخطة</div>
<h1 class="ar-h">خطة 12 أسبوع</h1>
<div class="rule teal"></div>
<p class="ar">{bi('وحدة كل أسبوع: أربع جلسات في الأسبوع، كل جلسة 45 دقيقة. لو عندك وقت أكتر، خد وحدة كل خمس أيام.')}</p>
<table class="toc" style="margin-top:5mm">{plan_rows}</table>
"""
    out.append(page(plan, folio=9, side="odd"))
    legend = f"""
<div class="kicker">دليل سريع</div>
<h1 class="ar-h">الاختصارات والمصطلحات</h1>
<div class="rule teal"></div>
<div class="two-col">
  <div>
    <table class="toc">
      <tr><td class="t-page">n</td><td class="t-title">{bi("اسم")}</td></tr>
      <tr><td class="t-page">v</td><td class="t-title">{bi("فعل")}</td></tr>
      <tr><td class="t-page">adj</td><td class="t-title">{bi("صفة")}</td></tr>
      <tr><td class="t-page">adv</td><td class="t-title">{bi("ظرف")}</td></tr>
      <tr><td class="t-page">phr</td><td class="t-title">{bi("عبارة")}</td></tr>
      <tr><td class="t-page">Pl.</td><td class="t-title">{bi("الجمع")}</td></tr>
    </table>
  </div>
  <div>
    <div class="box">
      <h3>ليه الشرح بالعربي؟</h3>
      <p style="margin:0">{bi('لأنك بتتعلم لغة تالتة أو رابعة، والشرح بلغتك بيوفر وقت كبير. التمارين والنصوص كلها باللغة اللي بتتعلمها من أول يوم.')}</p>
    </div>
  </div>
</div>
"""
    out.append(page(legend, folio=10, side="even"))
    notes = f"""
<div class="kicker">مساحة حرة</div>
<h1 class="ar-h">ملاحظاتك</h1>
<div class="rule teal"></div>
{''.join('<div class="dict" style="height:9mm"></div>' for _ in range(20))}
"""
    out.append(page(notes, folio=11, side="odd"))
    out.append(page('<div class="kicker">3LANG</div>', folio=12, side="even"))
    return out


def back_pages(lang: str, level: str, pack: dict, metas: list[dict], start: int) -> list[str]:
    """Answer keys, glossary, grammar index, audio list, notes, colophon."""
    la = LANG_AR[lang]
    out: list[str] = []
    f = start
    ex_by_id = {x["id"]: x for x in pack.get("exercises", [])}
    # --- answer keys, two units per page
    units = sorted(pack["units"], key=lambda u: u["order"])
    per_page = 6
    for i in range(0, len(units), per_page):
        cells = ""
        for u in units[i:i + per_page]:
            ids = [i2 for l in pack["lessons"] if l["unitId"] == u["id"] for i2 in l.get("exerciseIds", [])]
            ids = [x for x in ids if x in ex_by_id]
            rows = "".join(f'<tr><td class="p">{n}</td><td class="mean">{e(ex_by_id[x]["answer"])}</td></tr>'
                           for n, x in enumerate(ids, 1))
            cells += ('<div style="flex:1 1 30%;min-width:0">'
                      f'<h2 class="ar-h" style="font-size:11pt">{bi("الوحدة " + str(u["order"]))}</h2>'
                      f'<table class="idx" style="font-size:8.4pt">{rows}</table></div>')
        body = f"""
<div class="kicker">ملاحق</div>
<h1 class="ar-h">مفاتيح الإجابات</h1>
<div class="rule teal"></div>
<div style="display:flex;flex-wrap:wrap;gap:6mm">{cells}</div>
"""
        out.append(page(body, folio=f, side="odd" if f % 2 else "even", runhead=f"3LANG · {la} {level}"))
        f += 1
    # --- glossary: every word with its page
    word_pages = {}
    for m in metas:
        word_pages.update(m.get("word_pages", {}))
    vocab = sorted(pack["vocab"], key=lambda w: (w["lemma"].lower(), w["id"]))
    per = 24  # rows are tall (Arabic + article + lemma): 40 and 34 both ran into the footer
    for i in range(0, len(vocab), per):
        rows = ""
        for w in vocab[i:i + per]:
            pg = word_pages.get(w["id"], "")
            rows += (f'<tr><td class="p">{pg}</td><td class="mean">{bi(w["translations"]["ar"])}</td>'
                     f'<td class="w">{article_html(w, lang)}</td></tr>')
        body = f"""
<div class="kicker">مسرد الكلمات</div>
<h1 class="ar-h">كل كلمات المستوى {level}</h1>
<div class="rule teal"></div>
<table class="idx">{rows}</table>
"""
        out.append(page(body, folio=f, side="odd" if f % 2 else "even", runhead=f"3LANG · {la} {level}"))
        f += 1
    # --- grammar index
    grams = sorted(pack["grammar"], key=lambda g: g["title"]["en"].lower())
    half = (len(grams) + 1) // 2
    for ci, chunk in enumerate((grams[:half], grams[half:])):
        rows = ""
        for g in chunk:
            unit = next((u for u in units if g["id"] in u.get("grammarIds", [])), None)
            pg = next((m["unit_folio"] + 1 + 2 for m, u2 in zip(metas, units) if u2["id"] == unit["id"]), "") if unit else ""
            rows += f'<tr><td class="p">{pg}</td><td class="mean">{bi(g["title"]["ar"])}</td></tr>'
        body = f"""
<div class="kicker">فهرس الجرامر</div>
<h1 class="ar-h">نقاط الجرامر {ci + 1}</h1>
<div class="rule teal"></div>
<table class="idx">{rows}</table>
"""
        out.append(page(body, folio=f, side="odd" if f % 2 else "even", runhead=f"3LANG · {la} {level}"))
        f += 1
    # --- audio track list
    listens = [l for l in sorted(pack["lessons"], key=lambda l: (l["unitId"], l["order"])) if l["type"] == "listening"]
    per = 30
    for i in range(0, len(listens), per):
        rows = "".join(
            f'<tr><td class="p">{bi(str(n))}</td><td class="mean">{bi(l["title"]["ar"])}</td>'
            f'<td class="w">{e(l.get("audioId") or l["id"])}</td></tr>'
            for n, l in enumerate(listens[i:i + per], start=i + 1))
        body = f"""
<div class="kicker">الصوتيات</div>
<h1 class="ar-h">قائمة المقاطع الصوتية</h1>
<div class="rule teal"></div>
<p class="ar">{bi('كل مقطع بيتباع معاه رمز QR في صفحة الاستماع، ونفس المقطع متاح في التطبيق.')}</p>
<table class="idx">{rows}</table>
"""
        out.append(page(body, folio=f, side="odd" if f % 2 else "even", runhead=f"3LANG · {la} {level}"))
        f += 1
    body = f"""
<div class="kicker">ملاحظات</div>
<h1 class="ar-h">مساحة حرة</h1>
<div class="rule teal"></div>
{''.join('<div class="dict" style="height:9mm"></div>' for _ in range(20))}
"""
    out.append(page(body, folio=f, side="odd" if f % 2 else "even", runhead=f"3LANG · {la} {level}"))
    f += 1
    book = pack.get("level", {}).get("book", {})
    colophon = f"""
<div class="kicker">كولوفون</div>
<h1 class="ar-h">بيانات الطبعة</h1>
<div class="rule teal"></div>
<div class="colophon" style="text-align:right;font-size:9.5pt;line-height:1.9">
{bi(f'3Lang · {la} · المستوى {level} · {book.get("edition", "الطبعة الأولى 2026")}')}<br>
{bi(f'{len(pack["units"])} وحدة · {len(pack["vocab"])} كلمة · {len(pack["sentences"])} جملة · {len(pack["grammar"])} نقطة جرامر · {len(pack["texts"])} نص')}<br>
{bi('المقاس 176 × 250 مم (B5) · نزيف 3 مم · هوامش داخلية 20 مم وخارجية 15 مم')}<br>
{bi('خطوط: Noto Naskh Arabic وNoto Serif وLiberation Sans (رخصة OFL)')}<br>
{bi(f'المحتوى: 3Lang original content · رخصة {book.get("license", "CC BY-SA 4.0")}')}<br>
{bi('مولّد آليًا من ملفات المحتوى: content/pipeline/book')}
</div>
"""
    out.append(page(colophon, folio=f, side="odd" if f % 2 else "even"))
    return out


def render_volume(lang: str, level: str, zooms: dict | None = None) -> tuple[str, list[str]]:
    """Whole volume: front matter, every unit, back matter."""
    pack = load(lang, level)
    units = sorted(pack["units"], key=lambda u: u["order"])
    rendered: list[tuple[dict, int, list[str], dict]] = []
    folio = 13
    for u in units:
        pages, meta = build(lang, level, u["order"], first_folio=folio,
                            include_cover=False, include_back=False)
        while len(pages) % 2:  # keep unit openers on rectos
            pages.append(page(f'<div class="kicker">{bi(f"الوحدة {u[chr(111)+chr(114)+chr(100)+chr(101)+chr(114)]}")}</div>'
                              '<h1 class="ar-h">ملاحظاتك</h1><div class="rule teal"></div>'
                              + "".join('<div class="dict" style="height:9mm"></div>' for _ in range(18)),
                              folio=folio + len(pages), side="odd" if (folio + len(pages)) % 2 else "even"))
        rendered.append((u, folio, pages, meta))
        folio += len(pages)
    unit_folios = [(u, f, {"grammar_title": (next((g["title"]["ar"] for g in pack["grammar"]
                                                   if g["id"] in u.get("grammarIds", [])), ""))})
                   for u, f, _pages, _m in rendered]
    front = front_pages(lang, level, pack, unit_folios)
    back = back_pages(lang, level, pack, [m for _u, _f, _p, m in rendered], folio)
    pages = front + [pg for _u, _f, pgs, _m in rendered for pg in pgs] + back
    if zooms:
        pages = apply_zoom(pages, zooms)
    title = f"3Lang {LANG_AR[lang]} {level} · كتاب الطالب"
    return assemble(pages, lang, level, title), pages


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", default="de")
    ap.add_argument("--level", default="A1")
    ap.add_argument("--unit", type=int, default=None, help="render one unit as a sample")
    ap.add_argument("--out", default=str(OUT_DIR))
    ap.add_argument("--pdf", action="store_true", help="also print the HTML to PDF with headless Chrome")
    ap.add_argument("--fit", action="store_true",
                    help="measure the rendered PDF and shrink any page that runs past the bottom margin")
    ap.add_argument("--fit-map", default=None, help="JSON map of page number to zoom to apply")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    if args.unit:
        pages, _meta = build(args.lang, args.level, args.unit)
        html = assemble(pages, args.lang, args.level,
                        f"3Lang {LANG_AR[args.lang]} {args.level} · unit {args.unit}")
        name = f"{args.lang}-{args.level}-u{args.unit:02d}-sample"
    else:
        zooms = json.loads(Path(args.fit_map).read_text()) if args.fit_map else {}
        html, _pages = render_volume(args.lang, args.level, zooms)
        name = f"{args.lang}-{args.level}-book"
    target = out / f"{name}.html"
    target.write_text(html, encoding="utf-8")
    print(target)
    if args.pdf:
        import subprocess
        pdf = out / f"{name}.pdf"
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
                        "--no-pdf-header-footer", "--virtual-time-budget=8000",
                        f"--print-to-pdf={pdf}", str(target)], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(pdf)
        if args.fit:
            zooms = zooms if not args.unit else {}
            for _round in range(6):
                bad = measure_overflow(pdf)
                if not bad:
                    print(f"fit: clean, {len(zooms)} page(s) scaled")
                    break
                print(f"fit round {_round + 1}: {len(bad)} page(s) over the bottom margin {bad[:12]}")
                for pg in bad:
                    zooms[str(pg)] = round(max(0.86, zooms.get(str(pg), 1.0) - 0.03), 3)
                html, _pages = render_volume(args.lang, args.level, zooms)
                target.write_text(html, encoding="utf-8")
                subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
                                "--no-pdf-header-footer", "--virtual-time-budget=8000",
                                f"--print-to-pdf={pdf}", str(target)], check=True,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            else:
                print("fit: still over the margin after 6 rounds")
            (out / f"{name}-fit.json").write_text(json.dumps(zooms, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
