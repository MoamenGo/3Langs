// The exact videos behind the app's video buttons. A button such as
// "Easy German on this topic" used to open a YouTube search; now it plays
// a chosen video inside the app. The picks are found ahead of time by
// content/pipeline/videos.py and shipped in assets/content/videos.json.
// When a search is missing there, the phone app asks YouTube itself.

import 'dart:convert';

import 'package:flutter/foundation.dart' show kIsWeb;
import 'package:flutter/services.dart' show AssetBundle, rootBundle;
import 'package:http/http.dart' as http;

class VideoPick {
  const VideoPick({required this.id, this.title = '', this.channel = ''});
  final String id;
  final String title;
  final String channel;

  factory VideoPick.fromJson(Map<String, dynamic> j) => VideoPick(
    id: j['id'] as String,
    title: (j['title'] as String?) ?? '',
    channel: (j['channel'] as String?) ?? '',
  );
}

class VideoPicks {
  VideoPicks({this.searches = const {}, this.channels = const {}});
  final Map<String, List<VideoPick>> searches;

  /// Channel handle (`@EasyGerman`) to its uploads playlist id.
  final Map<String, String> channels;

  factory VideoPicks.fromJson(Map<String, dynamic> j) => VideoPicks(
    searches: {
      for (final e in ((j['searches'] as Map?) ?? const {}).entries)
        e.key as String: [
          for (final v in e.value as List)
            VideoPick.fromJson((v as Map).cast<String, dynamic>()),
        ],
    },
    channels: ((j['channels'] as Map?) ?? const {}).cast<String, String>(),
  );

  static Future<VideoPicks>? _loading;

  /// Where the picks are read from: the APK, or newer picks downloaded from
  /// the repo (set in main()).
  static AssetBundle source = rootBundle;

  /// Reads the picks again on next use, after a content update.
  static void reload() => _loading = null;

  /// The bundled picks, loaded once.
  static Future<VideoPicks> load() => _loading ??= () async {
    try {
      final raw = await source.loadString('assets/content/videos.json');
      return VideoPicks.fromJson(jsonDecode(raw) as Map<String, dynamic>);
    } catch (_) {
      return VideoPicks();
    }
  }();

  /// For tests.
  static void debugSet(VideoPicks picks) => _loading = Future.value(picks);
}

/// The key a YouTube search link is stored under, or null when [url] is not
/// a search: `yt|<query>` for youtube.com/results, `@Handle|<query>` for a
/// search inside one channel.
String? searchKey(Uri url) {
  final host = url.host.replaceFirst('www.', '').replaceFirst('m.', '');
  if (host != 'youtube.com') return null;
  final seg = url.pathSegments;
  if (seg.length == 1 && seg.first == 'results') {
    final q = url.queryParameters['search_query'];
    return q == null ? null : 'yt|$q';
  }
  if (seg.length == 2 && seg.first.startsWith('@') && seg[1] == 'search') {
    final q = url.queryParameters['query'];
    return q == null ? null : '${seg.first}|$q';
  }
  return null;
}

/// Videos for a search link: the bundled picks, or (on the phone app) the
/// top results YouTube gives for it now. Empty when none can be found.
Future<List<VideoPick>> videosFor(Uri search) async {
  final key = searchKey(search);
  if (key == null) return const [];
  final picks = (await VideoPicks.load()).searches[key];
  if (picks != null && picks.isNotEmpty) return picks;
  // A browser can't read YouTube's pages (CORS); the phone app can.
  if (kIsWeb) return const [];
  try {
    final res = await http
        .get(search, headers: {'Accept-Language': 'en'})
        .timeout(const Duration(seconds: 10));
    if (res.statusCode != 200) return const [];
    return parseSearchPage(res.body);
  } catch (_) {
    return const [];
  }
}

/// The first videos on a YouTube search page, in order.
List<VideoPick> parseSearchPage(String html, {int max = 4}) {
  final out = <VideoPick>[];
  final seen = <String>{};
  final re = RegExp(
    r'"videoRenderer":\{"videoId":"([A-Za-z0-9_-]{11})".*?"title":\{"runs":\[\{"text":"((?:[^"\\]|\\.)*)"',
  );
  for (final m in re.allMatches(html)) {
    final id = m.group(1)!;
    if (!seen.add(id)) continue;
    var title = m.group(2)!;
    try {
      title = jsonDecode('"$title"') as String;
    } catch (_) {}
    out.add(VideoPick(id: id, title: title));
    if (out.length == max) break;
  }
  return out;
}
