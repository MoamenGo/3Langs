// Course lexicon: every word of every bundled course pack (German, Dutch and
// Swedish, A0 to C1), joined by the shared concept id so one meaning shows
// its word in each language plus the English and Arabic meaning. The
// dictionary search looks through it so a word can be found in any of the
// app's languages, not only in the learner's own dictionary.

import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/lang/lang.dart';
import '../../core/providers.dart';
import '../../data/models/content.dart';
import 'models.dart';

/// One language's word for a concept.
class LexWord {
  const LexWord({
    required this.lang,
    required this.lemma,
    this.article,
    this.plural,
    this.ipa,
    this.en = '',
    this.ar = '',
    this.example,
    this.exampleEn,
    this.exampleAr,
  });
  final String lang;
  final String lemma;
  final String? article;
  final String? plural;
  final String? ipa;

  /// This word's own meaning; it can differ from the concept's, e.g. a
  /// note on a false friend.
  final String en;
  final String ar;
  final String? example;
  final String? exampleEn;
  final String? exampleAr;

  /// "der Name" for nouns, the plain lemma otherwise.
  String get display => article == null ? lemma : '$article $lemma';
}

/// One meaning with its word in every course language.
class LexConcept {
  LexConcept({
    required this.id,
    required this.level,
    required this.pos,
    required this.en,
    required this.ar,
    required this.words,
  });
  final String id;
  final String level;
  final String pos;
  final String en;
  final String ar;

  /// Course language code (`de`, `nl`, `sv`) -> word.
  final Map<String, LexWord> words;

  String meaning(String ui) => ui == 'ar' && ar.isNotEmpty ? ar : en;

  /// The dictionary group a concept gets when the learner saves it.
  String get group => 'course.$id';
}

/// Every concept of every bundled pack, in course order (A0 first).
final courseLexiconProvider = FutureProvider<List<LexConcept>>((ref) async {
  final packs = await ref.watch(allContentProvider.future);
  return buildLexicon(packs);
});

List<LexConcept> buildLexicon(List<LevelContent> packs) {
  final byId = <String, LexConcept>{};
  final sorted = [...packs]
    ..sort(
      (a, b) => cefrLevels
          .indexOf(a.level.id)
          .compareTo(cefrLevels.indexOf(b.level.id)),
    );
  for (final pack in sorted) {
    for (final v in pack.vocab.values) {
      final id = v.conceptId;
      final lang = v.lang;
      if (id == null || lang == null) continue;
      final sentence = v.sentenceIds.isEmpty
          ? null
          : pack.sentences[v.sentenceIds.first];
      final word = LexWord(
        lang: lang.name,
        lemma: v.lemma,
        article: v.article,
        plural: v.plural,
        ipa: v.ipa,
        en: v.translations.values['en'] ?? '',
        ar: v.translations.values['ar'] ?? '',
        example: sentence?.text,
        exampleEn: sentence?.translations.values['en'],
        exampleAr: sentence?.translations.values['ar'],
      );
      final c = byId[id];
      if (c == null) {
        byId[id] = LexConcept(
          id: id,
          level: v.level,
          pos: v.pos,
          en: v.translations.values['en'] ?? '',
          ar: v.translations.values['ar'] ?? '',
          words: {lang.name: word},
        );
      } else {
        c.words.putIfAbsent(lang.name, () => word);
      }
    }
  }
  return byId.values.toList();
}

/// The course languages, in the order the dictionary shows them.
const courseLangs = ['de', 'nl', 'sv'];

/// Flags for the course and meaning languages, when the learner's language
/// list has no entry for them.
const fallbackFlags = {
  'de': '🇩🇪',
  'nl': '🇳🇱',
  'sv': '🇸🇪',
  'en': '🇬🇧',
  'ar': '🇪🇬',
};

/// Speech settings for a course language the learner's list lacks.
LanguageDef? fallbackLanguage(String code) {
  for (final l in Lang.values) {
    if (l.name == code) {
      return LanguageDef(
        code: code,
        name: l.nameEn,
        nameAr: l.nameAr,
        nativeName: l.nameEn,
        flag: fallbackFlags[code] ?? '',
        tts: l.tts,
      );
    }
  }
  return null;
}

// ---- Search ----------------------------------------------------------------

final _arabicMarks = RegExp('[ً-ٰٟـ]');
final _punct = RegExp(r'''[\s,;:/()\[\]!?.¿¡"'«»„“”…\-]+''');
const _fold = {
  'ä': 'a', 'à': 'a', 'á': 'a', 'â': 'a', 'å': 'a', 'æ': 'ae', //
  'ö': 'o', 'ò': 'o', 'ó': 'o', 'ô': 'o', 'ø': 'o', //
  'ü': 'u', 'ù': 'u', 'ú': 'u', 'û': 'u', //
  'é': 'e', 'è': 'e', 'ê': 'e', 'ë': 'e', //
  'í': 'i', 'ì': 'i', 'î': 'i', 'ï': 'i', //
  'ç': 'c', 'ñ': 'n', 'ß': 'ss', //
  'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ٱ': 'ا', //
  'ة': 'ه', 'ى': 'ي', 'ؤ': 'و', 'ئ': 'ي', //
};

/// Lower case without accents, umlauts, Arabic vowel marks or letter
/// variants, so "hauser" finds "Häuser" and "منزل" finds "مَنْزِل".
String foldForSearch(String s) {
  final lower = s.toLowerCase().replaceAll(_arabicMarks, '');
  final b = StringBuffer();
  for (final r in lower.runes) {
    final ch = String.fromCharCode(r);
    b.write(_fold[ch] ?? ch);
  }
  return b.toString().replaceAll(_punct, ' ').trim();
}

const _leadingWords = {
  'to', 'the', 'a', 'an', //
  'der', 'die', 'das', 'de', 'het', 'een', 'en', 'ett', 'sich', 'att',
  'ال',
};

/// How well [field] matches the folded query [q]: 0 for no match, higher
/// for exact word matches than for prefixes or text inside a word.
int fieldScore(String field, String q) {
  if (q.isEmpty || field.isEmpty) return 0;
  final f = foldForSearch(field);
  if (f.isEmpty) return 0;
  if (f == q) return 100;
  final words = f.split(' ');
  // "to go" and "das Haus" count as exact for "go" and "haus".
  final core = words.where((w) => !_leadingWords.contains(w)).join(' ');
  if (core == q) return 95;
  // Arabic article written together with the word: البيت -> بيت.
  if (q.length > 1 && f.startsWith('ال') && f.substring(2) == q) return 90;
  if (words.contains(q)) return 80;
  if (f.startsWith(q) || core.startsWith(q)) return 60;
  if (words.any((w) => w.startsWith(q) || w.startsWith('ال$q'))) return 50;
  if (f.contains(q)) return 20;
  return 0;
}

/// Splits a meaning like "house, home; building" into its parts.
Iterable<String> _senses(String meaning) =>
    meaning.split(RegExp('[,;/،؛]')).map((s) => s.trim());

int _bestOf(Iterable<String> fields, String q) {
  var best = 0;
  for (final f in fields) {
    final s = fieldScore(f, q);
    if (s > best) best = s;
  }
  return best;
}

/// A concept that matched, with the languages whose line matched.
class LexHit {
  const LexHit(this.concept, this.score, this.matched);
  final LexConcept concept;
  final int score;

  /// `de`, `nl`, `sv`, `en` or `ar`.
  final Set<String> matched;
}

/// Concepts whose word (in any course language, with article or plural),
/// English meaning, Arabic meaning or pronunciation matches [query], best
/// first.
List<LexHit> searchLexicon(List<LexConcept> lexicon, String query) {
  final q = foldForSearch(query);
  if (q.isEmpty) return const [];
  final hits = <LexHit>[];
  for (final c in lexicon) {
    var best = 0;
    final matched = <String>{};
    void take(String lang, int score) {
      if (score == 0) return;
      matched.add(lang);
      if (score > best) best = score;
    }

    for (final w in c.words.values) {
      take(w.lang, _bestOf([w.lemma, w.display, ?w.plural], q));
      // Pronunciation only counts when it is the whole match.
      if (w.ipa != null &&
          foldForSearch(w.ipa!.replaceAll(RegExp('[\\[\\]/ˈˌː]'), '')) == q) {
        take(w.lang, 40);
      }
    }
    // Meanings rank a little below the word itself.
    final en = {c.en, for (final w in c.words.values) w.en};
    final ar = {c.ar, for (final w in c.words.values) w.ar};
    take('en', (_bestOf([...en, ...en.expand(_senses)], q) * 0.95).round());
    take('ar', (_bestOf([...ar, ...ar.expand(_senses)], q) * 0.95).round());
    if (best > 0) hits.add(LexHit(c, best, matched));
  }
  hits.sort((a, b) => b.score.compareTo(a.score));
  return hits;
}

/// Score of a learner's own dictionary entry for [query] (0 = no match).
int entryScore(DictEntry e, String query) {
  final q = foldForSearch(query);
  if (q.isEmpty) return 1;
  final word = _bestOf([
    e.term,
    if (e.gender.isNotEmpty) '${e.gender} ${e.term}',
  ], q);
  final meaning = _bestOf([
    e.meaningEn,
    ..._senses(e.meaningEn),
    e.meaningAr,
    ..._senses(e.meaningAr),
  ], q);
  final other = _bestOf([e.ipa, e.example, e.note, ...e.tags], q);
  final scores = [word, (meaning * 0.95).round(), other ~/ 4];
  final best = scores.reduce((a, b) => a > b ? a : b);
  // Text found inside an example or note still counts, a little.
  return best == 0 && other > 0 ? 1 : best;
}
