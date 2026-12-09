# Which level owns which words

The three languages are built from one shared list per level, and the builder
drops a row when any of the three languages already teaches that word
(`skipped_concepts` in `content/pipeline/build_levels.py`). That keeps the three
courses teaching the same concepts in the same order, but it also means a word
listed at two levels lands in the earlier one and the later level silently
loses it.

This note fixes the allocation so the B1-C1 builds follow it instead of
rediscovering it a row at a time.

## The rules

1. **A word belongs to the lowest level that needs it.** If A2 needs "invoice",
   A2 owns it and B1 does not list it again.
2. **A later level never lists a word an earlier level owns.** Repeating it
   costs the later level a row and gains nothing: the dedupe drops it.
3. **Replace, do not delete.** When a row collides, write a new word in the same
   domain instead of removing the row, or the unit loses a word and the level
   drifts under its target.
4. **No level goes under 100 words.** `app/test/content_test.dart` fails a level
   below that, so a collision that starves a later level breaks CI rather than
   just thinning the level.
5. **All three languages together.** Every row carries German, Dutch, Swedish,
   Arabic and English; a row missing one of them drops out of that language's
   pack and the three levels stop matching.

## Targets and the current state

Run `python3 content/pipeline/check_ownership.py` for the live numbers. It
prints, per level, the word count, the target, the floor and the reading texts,
and exits non-zero when a level is under the floor.

| level | words now | target | reading texts |
|---|---|---|---|
| A0 | 53 | 50 | 1 |
| A1 | 663 | 650 | 9 |
| A2 | 675 | 670 | 5 |
| B1 | 676 | 660-700 | 5 |
| B2 | 662 | 660-700 | 5 |
| C1 | 104 | 900 | 0 |

B2 is done for this pass at 662 words per language with five reading texts
(units 1, 2, 3, 4 and 6) and a thirty-item mock exam in the review unit. C1
sits at 104 after the rebuild: its own source list drops three rows to internal
duplicates (`Fazit`, `Nachweis`, `hervorheben`), not to a collision with B2 -
there is no B2/C1 lemma overlap in any of the three languages. It is above the
floor of 100 and gets topped up in the C1 pass.

The B1 target for this pass is 660-700 words per language: that is a realistic
size for a B1 volume and it is what the three books were built to. The 900 in
the table is the deepening target for a later pass, not a number this pass
chased. A1 and A2 targets come from the CEFR vocabulary lists: Goethe's Wortliste has
about 650 words for A1 and about 1300 cumulative for A2, so roughly 650 new
words per level. The B2 and C1 targets are the project's own and provisional;
the CEFR cumulative estimates for those levels are far higher, so they are a
floor for the work rather than the end of it.

## Domain map

Each level introduces its own fields, and a later level goes deeper into the
same field with different words rather than repeating the earlier ones.

| level | fields it introduces |
|---|---|
| A0 | greetings, family, numbers, home, food basics |
| A1 | shopping and prices, daily routine, free time, the town, travel basics, body and health, work and study basics |
| A2 | past narration, relationships, clothes and appearance, housing and moving, work life, media and technology, health and fitness, holidays, food culture, services and authorities, celebrations |
| B1 | opinions and argument, education and learning, society and environment, work relations, media analysis, culture and reading |
| B2 | abstract and professional topics, policy, science, economics, media critique, negotiation |
| C1 | academic and formal register, idiom, nuance, argument structure, specialised fields |

## What went wrong once

The first A2 pass taught "course", "application", "CV", "interview", "employer",
"contract", "article", "news", "opinion", "client", "hospital", "emergency" and
a handful of verbs and adjectives that B1 was already carrying. The dedupe took
them out of B1, B1 fell from 146 to 91 words, and app CI failed on the floor.
The twenty rows were removed from A2 and B1 went back to 102. Under rule 1 those
words are B1's, and A2 gets different words in the same fields.

## B1 build plan (done)

B1 carries 15 content units plus the review unit and has to reach 660-700 words
per language. At the start of the B1 pass it held 101 words, about seven per
unit, so the plan is roughly 27 more words per unit, all of them inside the
fields B1 owns: opinions and argument, education and learning, society and
environment, work relations, media analysis, culture and reading.

Order of work, so a half-finished level is still coherent:

1. Vocabulary first, unit by unit, checking every candidate against the taught
   lemmas of A0, A1, A2, B2 and C1 before it is written in. A row that belongs
   to another level is dropped, not moved: the later levels must keep their own
   words (rule 1).
2. Sentences per unit, so each new word appears in a sentence the cloze pass can
   cut from.
3. Five or more reading texts, the same texts in de, nl and sv.
4. Review sheets, then the three volumes with --fit and the scaled-page check.

State at the end of the pass: 676 words per language (u01-u15 hold 55, 45, 40,
54, 60, 46, 40, 49, 48, 66, 30, 61, 25, 20, 37), 156 sentences, five reading
texts in de, nl and sv, and 98 lessons. Each of the three volumes renders at 209
pages; the fit pass scaled 25 pages in German, 13 in Dutch and 3 in Swedish.

## Theme placement guard

Every vocabulary row carries a `theme` field: the unit order it belongs to. The
builder writes it from `THEME_OF` in `content/data/levels/b1.py`, a map from
concept to unit order that also holds the overrides where a concept name
misleads the theme classifier. `content/pipeline/validate.py` fails a row whose
theme does not match the unit it sits in, the same way it already fails an
exercise filed under the wrong lesson:

    de.b1.vocab.xyz: theme 5 filed under unit de.b1.u09 (order 9)

The guard is what stops the problem below from returning silently. A1 and A2
were rebuilt after the guard existed and both pass it with no rows to fix.

## Why the B1 vocabulary moved

The first B1 pass wrote words unit by unit against the field map. That put
environment words in u05 and society words in u10, but it also spread a long
tail of words that belonged to neither into whatever unit was open. A theme
check over the built pack found the mismatch, so every row was re-bucketed by
theme: 122 rows that duplicated another row or overloaded their theme were
dropped, seven more that collided with B2 or C1 lemmas were removed, and the
sentences and the five reading texts moved with their words. Each unit now
holds words from one theme, and each reading text sits in the unit whose words
gloss it.

## B2 state

B2's vocabulary pass is done at 662 words per language, inside the 660-700
window, spread over u01-u13. Twenty-eight candidate rows were dropped because
C1 already owns the lemma (C1 keeps them under rule 1, and C1 stayed at 107);
a few more were dropped by the cross-level dedupe against A1, A2 and B1.

Still to do on B2, in the order this note sets out: sentences (39 of about 156
written), five reading texts in de, nl and sv, the review unit and mock exam
content, review sheets, then the three volumes with --fit and the scaled-page
check.

## C1 at 107

C1 holds 107 words, one below the 108 it held before this pass: seven rows it
carried were also listed in B1, and B1 keeps them under rule 1. 107 is accepted
for now and noted here rather than topped up in this pass. C1 gets its own pass
on the same order of work as B1: vocabulary, sentences, texts, review sheets,
then the volume with --fit.
