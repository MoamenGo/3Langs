import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:three_lang/core/lang/lang.dart';
import 'package:three_lang/data/models/content.dart';
import 'package:three_lang/data/repositories/content_repository.dart';
import 'package:three_lang/features/polyglot/course_lexicon.dart';
import 'package:three_lang/features/polyglot/dictionary_screen.dart';

import 'screens_test.dart' show pumpScreen;

List<LexConcept> _lexicon() => buildLexicon([
  for (final lang in Lang.values)
    for (final level in ContentRepository.packLevels)
      LevelContent.fromJson(
        jsonDecode(
          File('assets/content/${lang.name}/${level.toLowerCase()}.json')
              .readAsStringSync(),
        ) as Map<String, dynamic>,
      ),
]);

void main() {
  group('folding', () {
    test('ignores case, umlauts and Arabic marks', () {
      expect(foldForSearch('Häuser'), 'hauser');
      expect(foldForSearch('Straße'), 'strasse');
      expect(foldForSearch('مَنْزِل'), 'منزل');
      expect(foldForSearch('أهلًا'), 'اهلا');
      expect(foldForSearch('مدرسة'), foldForSearch('مدرسه'));
    });

    test('exact words rank above words that only contain the query', () {
      expect(
        fieldScore('das Haus', 'haus'),
        greaterThan(fieldScore('Haustür', 'haus')),
      );
      expect(fieldScore('to go', 'go'), greaterThan(fieldScore('good', 'go')));
      expect(
        fieldScore('البيت', 'بيت'),
        greaterThan(fieldScore('بيتزا', 'بيت')),
      );
    });
  });

  group('course lexicon', () {
    final lexicon = _lexicon();

    test('joins German, Dutch and Swedish words by concept', () {
      final house = lexicon.firstWhere((c) => c.id == 'c.a1.house');
      expect(house.words.keys, containsAll(['de', 'nl', 'sv']));
      expect(house.words['de']!.display, 'das Haus');
      expect(house.ar, isNotEmpty);
    });

    test('a word in any language finds the same meaning', () {
      for (final q in ['Haus', 'huis', 'hus', 'house', 'بيت', 'HAUS']) {
        final hits = searchLexicon(lexicon, q);
        expect(hits.first.concept.id, 'c.a1.house', reason: q);
      }
      expect(searchLexicon(lexicon, 'huis').first.matched, contains('nl'));
      expect(searchLexicon(lexicon, 'بيت').first.matched, contains('ar'));
    });

    test('a word with several meanings shows each of them', () {
      // Dutch "bank" is a sofa, a bench and a bank; Swedish "tid" is time
      // and an appointment.
      final tid = searchLexicon(lexicon, 'tid');
      expect(tid.length, greaterThan(1));
      final bank = searchLexicon(lexicon, 'bank');
      expect(bank.map((h) => h.concept.id), contains('c.a1.sofa'));
    });

    test('words without umlauts still match', () {
      final hits = searchLexicon(lexicon, 'apfel');
      expect(hits.first.concept.id, 'c.a1.apple');
      expect(searchLexicon(lexicon, 'tschuss'), isNotEmpty);
    });
  });

  testWidgets('search button shows course words in every language', (
    tester,
  ) async {
    tester.view.physicalSize = const Size(1200, 2400);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    await pumpScreen(
      tester,
      const DictionaryScreen(),
      locale: const Locale('en'),
    );
    await tester.enterText(find.byKey(const Key('dict-search')), 'apfel');
    await tester.tap(find.byKey(const Key('dict-search-go')));
    await tester.pump();
    expect(find.byKey(const ValueKey('course-c.a1.apple')), findsOneWidget);
    for (final l in ['de', 'nl', 'sv']) {
      expect(
        find.byKey(Key('course-word-c.a1.apple-$l')),
        findsOneWidget,
        reason: l,
      );
    }
    await tester.tap(find.byKey(const Key('course-save-c.a1.apple')));
    await tester.pump();
    expect(find.byKey(const Key('course-save-c.a1.apple')), findsNothing);
    // A word the learner already has with another meaning still shows
    // its other meanings: Swedish "tid" is time (saved) and appointment.
    await tester.enterText(find.byKey(const Key('dict-search')), 'tid');
    await tester.pump();
    expect(find.byKey(const ValueKey('group-c.time')), findsOneWidget);
    expect(
      find.byKey(const ValueKey('course-c.a2.appointment')),
      findsOneWidget,
    );
    await tester.enterText(find.byKey(const Key('dict-search')), 'apfel');
    await tester.pump();
    // Saved, it now shows in the learner's own dictionary instead.
    expect(
      find.byKey(const ValueKey('group-course.c.a1.apple')),
      findsOneWidget,
    );
  });
}
