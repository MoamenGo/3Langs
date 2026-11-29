import 'dart:convert';

import 'package:crypto/crypto.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:three_lang/data/local/local_db.dart';
import 'package:three_lang/services/update/content_check.dart';
import 'package:three_lang/services/update/content_update.dart';

/// The APK's assets in a test: a map of asset key -> text.
class _Bundle extends CachingAssetBundle {
  _Bundle(this.files);
  final Map<String, String> files;
  @override
  Future<ByteData> load(String key) async {
    final t = files[key];
    if (t == null) throw StateError('no asset $key');
    return ByteData.sublistView(Uint8List.fromList(utf8.encode(t)));
  }
}

String _sha(String s) => sha256.convert(utf8.encode(s)).toString();

/// A published repo: files under [base] plus a manifest listing them.
MockClient _repo(
  Map<String, String> files, {
  int schema = kContentSchema,
  String version = '7-abc1234',
  Map<String, String> corrupt = const {},
  List<String>? requested,
}) => MockClient((req) async {
  final path = req.url.path.split('/content-live/').last;
  requested?.add(path);
  if (path == 'manifest.json') {
    return http.Response(
      jsonEncode({
        'schema': schema,
        'version': version,
        'files': {
          for (final e in files.entries)
            e.key: {'sha256': _sha(e.value), 'size': e.value.length},
          '../evil.json': {'sha256': 'x'},
        },
      }),
      200,
    );
  }
  final body = corrupt[path] ?? files[path];
  return body == null
      ? http.Response('nope', 404)
      : http.Response.bytes(utf8.encode(body), 200);
});

void main() {
  setUp(ContentUpdater.debugReset);

  const oldOutline = '{"levels":[]}';
  const newOutline = '{"levels":[],"note":"new"}';
  const videos = '{"searches":{},"channels":{}}';
  final bundle = _Bundle({
    'assets/content/course_outline.json': oldOutline,
    'assets/content/videos.json': videos,
  });

  test('downloads only changed files and serves them over the APK', () async {
    final db = await LocalDb.memory();
    final overlay = await ContentOverlay.open(db);
    final requested = <String>[];
    final updater = ContentUpdater(
      overlay,
      bundled: bundle,
      validate: checkContentFile,
      client: _repo({
        'course_outline.json': newOutline,
        'videos.json': videos, // unchanged
        'sv/a1.json': '{}', // a file this build does not use
      }, requested: requested),
    );

    final r = await updater.check();
    expect(r.status, ContentUpdateStatus.updated);
    expect(r.changed, 1);
    expect(requested, ['manifest.json', 'course_outline.json']);
    expect(overlay.version, '7-abc1234');

    final served = OverlayAssetBundle(overlay, bundle);
    expect(
      await served.loadString('assets/content/course_outline.json'),
      newOutline,
    );
    expect(await served.loadString('assets/content/videos.json'), videos);

    // Saved in the database: still there after the app restarts.
    final reopened = await ContentOverlay.open(db);
    expect(reopened.text('course_outline.json'), newOutline);

    // A second check finds nothing new.
    ContentUpdater.debugReset();
    final again = await ContentUpdater(
      reopened,
      bundled: bundle,
      client: _repo({'course_outline.json': newOutline, 'videos.json': videos}),
    ).check();
    expect(again.status, ContentUpdateStatus.upToDate);
  });

  test('a download with the wrong hash saves nothing', () async {
    final overlay = await ContentOverlay.open(await LocalDb.memory());
    final r = await ContentUpdater(
      overlay,
      bundled: bundle,
      client: _repo(
        {'course_outline.json': newOutline},
        corrupt: {'course_outline.json': '{"levels":[1]}'},
      ),
    ).check();
    expect(r.status, ContentUpdateStatus.failed);
    expect(overlay.fileCount, 0);
  });

  test('a file this build cannot read is rejected', () async {
    final overlay = await ContentOverlay.open(await LocalDb.memory());
    final r = await ContentUpdater(
      overlay,
      bundled: bundle,
      validate: checkContentFile,
      client: _repo({'course_outline.json': '{"levels":"oops"}'}),
    ).check();
    expect(r.status, ContentUpdateStatus.failed);
    expect(overlay.fileCount, 0);
  });

  test('content for a newer app is skipped', () async {
    final overlay = await ContentOverlay.open(await LocalDb.memory());
    final r = await ContentUpdater(
      overlay,
      bundled: bundle,
      client: _repo({
        'course_outline.json': newOutline,
      }, schema: kContentSchema + 1),
    ).check();
    expect(r.status, ContentUpdateStatus.needsAppUpdate);
    expect(overlay.fileCount, 0);
  });

  test('a saved copy is dropped once the APK ships the same file', () async {
    final overlay = await ContentOverlay.open(await LocalDb.memory());
    await overlay.apply(
      put: {
        'course_outline.json': (sha256: _sha(newOutline), text: newOutline),
      },
      remove: const [],
      version: '6',
    );
    final r = await ContentUpdater(
      overlay,
      bundled: _Bundle({'assets/content/course_outline.json': newOutline}),
      client: _repo({'course_outline.json': newOutline}),
    ).check();
    expect(r.status, ContentUpdateStatus.updated);
    expect(overlay.fileCount, 0);
    expect(overlay.version, isNull);
  });

  test('offline: nothing changes', () async {
    final overlay = await ContentOverlay.open(await LocalDb.memory());
    final r = await ContentUpdater(
      overlay,
      bundled: bundle,
      client: MockClient((_) async => throw http.ClientException('offline')),
    ).check();
    expect(r.status, ContentUpdateStatus.failed);
  });

  test('the real bundled packs pass the in-app check', () async {
    TestWidgetsFlutterBinding.ensureInitialized();
    for (final p in [
      'de/a1.json',
      'course_outline.json',
      'contrast.json',
      'videos.json',
    ]) {
      final text = await rootBundle.loadString('assets/content/$p');
      checkContentFile(p, jsonDecode(text));
    }
  });
}
