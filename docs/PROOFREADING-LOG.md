# Proofreading log

Every edit the proofreading pass makes, with the level, the unit, the field, the
before, the after and the reason. Uncertain cases are listed, never silently
rewritten.

## Pass 1: mechanical checks (done)

`content/pipeline/proofread.py` reads all eighteen built packs and checks:
missing Arabic or English meaning, a noun with no article, a noun with no
plural, an article outside the language's set, the same lemma taught twice in
one level, a sentence with no Arabic, and missing grammar text.

Result after this pass: 0 missing translations, 0 nouns without an article or
plural, 0 articles outside the set, 0 sentences without Arabic, 14 repeated
lemmas inside a level (table below).

### Edits made

| level | unit | field | before | after | reason |
|---|---|---|---|---|---|
| C1 | u04 | nl plural of *deficit* | `tekorten — collide with shortage nl tekort. Use "het deficit, deficits"` | `het deficit, deficits` | a working note had been left inside the Dutch cell of the top-up table; the row now names the Dutch word for deficit instead of colliding with *tekort* |

### Repeated lemmas inside one level

Most of these are homographs: the same spelling carrying two different
meanings, which are two legitimate cards. They stay, and the app should show
the part of speech next to the headword so a learner can tell them apart.

| level | lang | lemma | cards | difference | verdict |
|---|---|---|---|---|---|
| B1 | de | vertrauen | noun *das Vertrauen* / verb *vertrauen* | pos, article, meaning | homograph, keep both |
| A1 | nl | licht | adjective / noun *het licht* | pos, article, meaning | homograph, keep both |
| A2 | nl | druk | noun *de druk* / adjective | pos, article, meaning | homograph, keep both |
| A2 | nl | kruiden | noun *de kruiden* / verb | pos, article, meaning | homograph, keep both |
| B1 | nl | vertrouwen | noun *het vertrouwen* / verb | pos, article, meaning | homograph, keep both |
| B2 | nl | bot | noun *de bot* / adjective | pos, article, meaning | homograph, keep both |
| A1 | sv | ljus | adjective / noun *ett ljus* | pos, article, meaning | homograph, keep both |
| A1 | sv | hyra | noun *en hyra* / verb | pos, article, meaning | homograph, keep both |
| A1 | sv | resa | verb / noun *en resa* | pos, article, meaning | homograph, keep both |
| A1 | sv | fråga | verb / noun *en fråga* | pos, article, meaning | homograph, keep both |
| A1 | sv | rätt | noun *en rätt* / adjective | pos, article, meaning | homograph, keep both |

Three cases are the same part of speech taught twice, and each needs a
decision rather than a rule:

| level | lang | lemma | cards | difference | question |
|---|---|---|---|---|---|
| C1 | de | umfrage | `c.c1.survey` "survey" / `c.c1.poll` "opinion poll" | same noun, two glosses | one card with both glosses, or keep two? |
| C1 | nl | handhaven | `c.c1.uphold` "to uphold" / `c.c1.enforce` "to enforce" | same verb, two glosses | one card, or two? |
| C1 | nl | montage | `c.c1.editing` "editing" / `c.c1.montage` "montage" | same noun, two glosses | one card, or two? |

## Pass 2: the read-through (not started)

The linguistic read of every German, Dutch, Swedish and Arabic string for
article, plural, agreement, spelling and word order. It runs unit by unit and
lands in this file as a table in the same shape as the edit table above.
