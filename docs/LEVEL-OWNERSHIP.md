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
| A1 | 663 | 650 | 10 (de), 9 (nl, sv) |
| A2 | 305 | 670 | 1 |
| B1 | 102 | 900 | 0 |
| B2 | 100 | 900 | 0 |
| C1 | 102 | 900 | 0 |

A1 and A2 targets come from the CEFR vocabulary lists: Goethe's Wortliste has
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

## B1 build plan (in progress)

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

State at this pass: 356 words per language (up from 101 at the start of the pass),
45 sentences, no texts yet. Units u01-u08 now hold 21-24 new words each; u09-u15
are still at the old seven or eight per unit. Remaining: about 300 words, roughly
20 per unit across u09-u15 and a top-up on u02, u06 and u07 where the taught-lemma
check dropped rows; sentences for every unit; five reading texts; review sheets;
then the three volumes with --fit and the scaled-page check.
