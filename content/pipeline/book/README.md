# Printed course book

Renders the printed student book for one level and one language from the same
level JSON the Flutter app ships. Nothing in the book is authored separately:
contents, folios, running heads, glossary, grammar index, answer keys and the
audio list are all generated from `app/assets/content/{lang}/{level}.json`.

    python content/pipeline/book/render_book.py --lang de --level A1
    python content/pipeline/book/render_book.py --lang de --level A1 --pdf
    python content/pipeline/book/render_book.py --lang de --level A1 --unit 5 --pdf

The first form writes `out/de-A1-book.html`, the second also prints
`out/de-A1-book.pdf` with headless Chrome, and the third renders a single unit
as a sample.

## Page plan

| part | pages |
| --- | --- |
| front matter | 12 (half title, title, imprint, how to use, level map, sounds, contents, study plan, legend, notes) |
| each unit | 8 with two vocabulary lessons, 10 with three (opener, vocabulary, grammar, practice, listening, reading, review) |
| back matter | answer keys, glossary of every word with its page, grammar index, audio list, notes, colophon |

Front matter is 12 pages and unit length is padded to an even number, so every
unit opener lands on an odd folio: in a right-to-left binding page 1 is a
right-hand page, so an odd folio is the recto. This is the reason for the
notes page at the end of a unit that would otherwise be an odd length.

## Geometry and type

Trim 176 x 250 mm (B5), 3 mm bleed, 7 mm crop-mark area, single pages (never
spreads), mirrored margins: inside 20 mm, outside 15 mm, top 15 mm, bottom
17 mm. Arabic display and body Noto Naskh Arabic, target-language text Noto
Serif, small labels Liberation Sans at 7 pt. Brand colours come from
`docs/brand/icon.svg`: teal `#2A7B76`, light teal `#8FC7C1`, orange `#C87D28`.

Every Latin run inside Arabic text is wrapped in an isolated LTR span by
`bi()`. Without that the bidi algorithm reorders words and eats spaces, and
the repo's Arabic strings contain Latin glued to Arabic letters.

## Print pipeline

1. `render_book.py` writes HTML/CSS.
2. Headless Chrome prints it to PDF. Chrome's shaper handles Arabic correctly
   and embeds font subsets, but it emits unnamed Type 3 fonts for any face it
   cannot embed as a real font, which prepress rejects. That is why the small
   labels use Liberation Sans rather than Nimbus Sans: Nimbus Sans resolves to
   a Type 1 file and Chrome falls back to Type 3 outlines.
3. Ghostscript converts to CMYK and applies prepress settings:

        gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=pdfwrite -dPDFSETTINGS=/prepress \
           -sColorConversionStrategy=CMYK -sProcessColorModel=DeviceCMYK \
           -dEmbedAllFonts=true -dCompatibilityLevel=1.6 \
           -sOutputFile=out/de-A1-book-cmyk.pdf out/de-A1-book.pdf

4. PDF/X-4 needs a CMYK output intent profile. It has to come from the
   printer: this machine only carries FOGRA39 as a measurement target
   (`.ti3`), not as an output profile, so the X-4 step is the one part of the
   pipeline that cannot be closed here.

If a printer demands typographic control that HTML/CSS cannot give (Arabic
justification or kashida), the fallback is XeLaTeX with polyglossia and bidi
reading the same JSON. Do not take the book into a layout application: 18
volumes cannot be regenerated from the data that way.
