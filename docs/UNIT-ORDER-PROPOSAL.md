# Proposed unit order per level

A proposal only. Nothing here is applied: the units, their ids, the vocabulary
theme map and the book folios all move together, so the order should change
once, deliberately, with a rebuild and a re-render behind it.

The rules I ordered by, in this order of weight:

1. **Dependency.** A unit that teaches a structure later units use comes first.
2. **Frequency.** Among units that do not depend on each other, the one whose
   vocabulary a learner meets most often in the level's exams comes first.
3. **Register.** Concrete, personal topics before institutional and abstract
   ones at the same level.
4. **The review unit stays last** in every level, because it examines the level.

## A1: keep the current order

1 Greetings and introductions · 2 Family and numbers · 3 Home and living ·
4 Food and drink · 5 Shopping and prices · 6 Daily routine and time ·
7 Free time and hobbies · 8 In the city · 9 Travel and transport ·
10 Health and body · 11 Work and school · 12 Review

This already follows the order Goethe's A1 word list is built in, and every
unit's grammar is used by the ones after it (present tense, then accusative in
the food unit, then separable verbs in the daily routine). I would not move it.

## A2: services before media, clothes after moving house

Proposed: 1 My life story · 2 Friends and relationships · 3 Living and moving
house · 4 Clothes and appearance · 5 Work life · 6 Health and fitness ·
7 Travel and holidays · 8 Food culture · 9 Celebrations and traditions ·
10 Services and authorities · 11 Media and technology · 12 Review

Two moves. "Living and moving house" comes before "Clothes and appearance"
because the dative prepositions it teaches are what the clothes unit needs for
"in dem Mantel". "Services and authorities" moves ahead of "Media and
technology": appointments, forms and offices are what an A2 learner actually
has to do in the language, while media vocabulary is the least examinable topic
at this level and sits better next to the review.

## B1: formal letters move next to the job unit

Proposed: 1 Education and learning · 2 Living together · 3 Consumption and
money · 4 Job search and applications · 5 Formal letters and emails ·
6 Health system · 7 Environment and nature · 8 Media and news · 9 Politics and
society · 10 Culture and art · 11 Travel and mobility · 12 Relationships and
feelings · 13 Science and technology · 14 Sport and leisure · 15 Living abroad ·
16 Review

The one real defect in the current order is that job applications are unit 2
and the formal-letter register they are written in is unit 15. Moving the
letters to 5 means the application unit can use the register it teaches
instead of borrowing it forward. The rest is frequency: health system and
environment before media and politics, culture and travel before the two
lighter units, and "Living abroad" last because it recycles the whole level.

## B2: arguing early, because every later unit uses it

Proposed: 1 Work and careers · 2 Arguing and discussing · 3 Economy and
globalisation · 4 Science and research · 5 Media literacy · 6 Society and
values · 7 Law and everyday life · 8 Digital world · 9 Health and psychology ·
10 Environment and the future · 11 History · 12 Art and literature ·
13 Language and communication · 14 Review

"Arguing and discussing" is the productive skill the B2 exam is built on and it
is currently unit 13, after eleven content units have already asked the learner
to take a position. Moving it to 2 means the concession, counter-argument and
hedging structures are available for everything that follows. "Law and
everyday life" moves up beside the other institutional units, and the two
cultural units move down to where the level is winding up.

## C1: presenting early, varieties later

Proposed: 1 Academic language · 2 Presenting and debating · 3 Philosophy and
ethics · 4 Business language · 5 Politics and the EU · 6 Science communication ·
7 Literature and film · 8 Migration and identity · 9 Technology and ethics ·
10 Humour and idioms · 11 Regional varieties · 12 Review

Presenting and debating moves from 11 to 2 for the same reason as B2: the
discourse markers it teaches are used in every seminar-style unit after it.
"Humour and idioms" and "Regional varieties" move to the end, where they work
as the level's reward rather than as an entry requirement: both need a wide
vocabulary before they teach anything, and both are the units a learner is most
likely to meet outside a classroom.

## What applying it would cost

- Every unit id carries its order (`u04`), so ids, lesson ids, sentence ids and
  the vocabulary theme map have to move with the units, or the theme guard will
  fail rows filed under the wrong unit.
- The book's folio plan is built from the unit order, so all volumes of the
  affected levels need a re-render and a fresh fit map.
- The review sheets are generated per unit and would be regenerated with it.
- The exam items are drawn from the level's own content, so they survive the
  move, but their order in the review unit follows the new unit order.
