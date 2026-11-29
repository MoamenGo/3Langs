import 'package:flutter_test/flutter_test.dart';
import 'package:three_lang/core/lang/lang.dart';
import 'package:three_lang/features/course/grammar_view.dart';
import 'package:three_lang/features/german_roadmap/german_channels.dart';
import 'package:three_lang/features/video/video_picks.dart';
import 'package:three_lang/features/video/video_screen.dart';

void main() {
  test('playlists, videos and CyberGerman play embedded', () {
    final list = youtubeEmbedUrl(playlistUrl(superEasyGermanList))!;
    expect(list.host, 'www.youtube-nocookie.com');
    expect(list.path, '/embed/videoseries');
    expect(list.queryParameters['list'], superEasyGermanList);

    final video = youtubeEmbedUrl(
      Uri.parse('https://www.youtube.com/watch?v=abc123XYZ_0'),
    )!;
    expect(video.path, '/embed/abc123XYZ_0');

    final short = youtubeEmbedUrl(Uri.parse('https://youtu.be/abc123XYZ_0'))!;
    expect(short.path, '/embed/abc123XYZ_0');

    final cg = youtubeEmbedUrl(cyberGermanChannel)!;
    expect(cg.queryParameters['list'], 'UUfa9eEAxgERe-FvnKnKfxEQ');
  });

  test('searches and other pages are not embedded', () {
    expect(youtubeEmbedUrl(channelSearchUrl('@EasyGerman', 'Perfekt')), isNull);
    expect(
      youtubeEmbedUrl(Uri.parse('https://www.pieceofgerman.com/a1/week-1')),
      isNull,
    );
  });
  test('search buttons map to the keys videos.py stores', () {
    expect(
      searchKey(
        YouTubeCard.searchUrl('German sounds', Lang.de, 'grammar explained'),
      ),
      'yt|German sounds German grammar explained',
    );
    expect(
      searchKey(channelSearchUrl('@CyberGerman', 'Perfekt (past)')),
      '@CyberGerman|Perfekt past',
    );
    expect(searchKey(playlistUrl(superEasyGermanList)), isNull);
  });

  test('channel pages use the uploads list from videos.json', () {
    final u = youtubeEmbedUrl(
      Uri.parse('https://www.youtube.com/@EasyDutch'),
      channels: {'@EasyDutch': 'UUabc'},
    )!;
    expect(u.queryParameters['list'], 'UUabc');
  });

  test('reads the first videos off a YouTube search page', () {
    const page =
        '{"videoRenderer":{"videoId":"AAAAAAAAAAA","thumbnail":{},"title":{"runs":[{"text":"Perfekt \\u0026 Präteritum"}]}},'
        '{"videoRenderer":{"videoId":"BBBBBBBBBBB","title":{"runs":[{"text":"Second"}]}}';
    final v = parseSearchPage(page);
    expect(v.map((e) => e.id), ['AAAAAAAAAAA', 'BBBBBBBBBBB']);
    expect(v.first.title, 'Perfekt & Präteritum');
  });

  test('the bundled picks load', () async {
    TestWidgetsFlutterBinding.ensureInitialized();
    final picks = await VideoPicks.load();
    for (final list in picks.searches.values) {
      expect(list, isNotEmpty);
      for (final v in list) {
        expect(v.id, matches(RegExp(r'^[A-Za-z0-9_-]{11}$')));
      }
    }
  });

  test('the player says who embeds it, and it is not youtube.com', () {
    final u = youtubeEmbedUrl(Uri.parse('https://youtu.be/abc123XYZ_0'))!;
    final origin = Uri.parse(u.queryParameters['origin']!);
    expect(origin.scheme, 'https');
    expect(origin.host, isNot(contains('youtube')));
    expect(u.queryParameters['widget_referrer'], u.queryParameters['origin']);
    expect(u.queryParameters['enablejsapi'], '1');
  });
}
