// Live content updates: lessons, words, sentences, the contrast dictionary
// and the video picks update inside the app, straight from the GitHub repo,
// without downloading or reinstalling the APK.
//
// How it works:
// - Every push that changes `app/assets/content/` runs the "Content update"
//   workflow. It checks the packs and publishes them, with a `manifest.json`
//   listing each file's SHA-256, to the `content-live` branch.
// - The app reads that manifest (on start and from Settings), downloads only
//   the files whose hash differs from what it has, checks each download's
//   hash and that it parses, then saves them all at once in the local
//   database. If anything fails, nothing is saved.
// - [OverlayAssetBundle] serves a saved file in place of the bundled one, so
//   every screen picks up the new content after the next rebuild.
//
// Code and look changes still come as a new APK (see app_update.dart).

import 'dart:async';
import 'dart:convert';

import 'package:crypto/crypto.dart';
import 'package:flutter/services.dart';
import 'package:http/http.dart' as http;
import 'package:sembast/sembast.dart';

import '../../data/local/local_db.dart';

/// The content format this build understands. Bump it (and the app) when a
/// content change needs new code: older apps then skip that content until
/// they are updated. `content/pipeline/content_manifest.py` reads this line.
const kContentSchema = 1;

/// Where the "Content update" workflow publishes.
/// `--dart-define=CONTENT_BASE_URL=...` points a test build elsewhere.
const contentBaseUrl = String.fromEnvironment(
  'CONTENT_BASE_URL',
  defaultValue:
      'https://raw.githubusercontent.com/MoamenGo/3Langs/content-live/',
);

const _assetPrefix = 'assets/content/';

/// Files downloaded from the repo, kept in the local database and served in
/// place of the bundled copies.
class ContentOverlay {
  ContentOverlay(this._db);

  /// No saved files: everything comes from the APK (tests, first run).
  ContentOverlay.empty() : _db = null;

  final LocalDb? _db;
  final _store = stringMapStoreFactory.store('content_overlay');

  /// Path under assets/content/ (`de/a1.json`) -> file.
  final _files = <String, ({String sha256, String text})>{};
  String? _version;

  static const _versionKey = 'content_version';

  /// The published content version in use, or null for the bundled one.
  String? get version => _version;

  /// How many files currently come from the repo instead of the APK.
  int get fileCount => _files.length;

  static Future<ContentOverlay> open(LocalDb db) async {
    final o = ContentOverlay(db);
    await o._load();
    return o;
  }

  Future<void> _load() async {
    final db = _db;
    if (db == null) return;
    for (final r in await _store.find(db.db)) {
      final sha = r.value['sha256'], text = r.value['text'];
      if (sha is String && text is String) {
        _files[r.key] = (sha256: sha, text: text);
      }
    }
    _version = await db.getMeta<String>(_versionKey);
  }

  String? text(String path) => _files[path]?.text;
  String? sha(String path) => _files[path]?.sha256;

  /// Saves [put] and drops [remove] in one transaction.
  Future<void> apply({
    required Map<String, ({String sha256, String text})> put,
    required Iterable<String> remove,
    required String? version,
  }) async {
    final db = _db;
    if (db != null) {
      await db.db.transaction((t) async {
        for (final e in put.entries) {
          await _store.record(e.key).put(t, {
            'sha256': e.value.sha256,
            'text': e.value.text,
          });
        }
        for (final p in remove) {
          await _store.record(p).delete(t);
        }
        if (version == null) {
          await db.meta.record(_versionKey).delete(t);
        } else {
          await db.meta.record(_versionKey).put(t, version);
        }
      });
    }
    _files.addAll(put);
    for (final p in remove) {
      _files.remove(p);
    }
    _version = version;
  }
}

/// Serves `assets/content/...` from the [ContentOverlay] when it has a newer
/// copy, and everything else from [fallback] (the APK's own assets).
class OverlayAssetBundle extends AssetBundle {
  OverlayAssetBundle(this.overlay, [AssetBundle? fallback])
    : fallback = fallback ?? rootBundle;

  final ContentOverlay overlay;
  final AssetBundle fallback;

  String? _overlayText(String key) => key.startsWith(_assetPrefix)
      ? overlay.text(key.substring(_assetPrefix.length))
      : null;

  @override
  Future<ByteData> load(String key) async {
    final t = _overlayText(key);
    if (t == null) return fallback.load(key);
    final bytes = Uint8List.fromList(utf8.encode(t));
    return ByteData.sublistView(bytes);
  }

  @override
  Future<String> loadString(String key, {bool cache = true}) async =>
      _overlayText(key) ?? await fallback.loadString(key, cache: cache);

  @override
  Future<T> loadStructuredData<T>(
    String key,
    Future<T> Function(String value) parser,
  ) async => parser(await loadString(key));

  @override
  void evict(String key) => fallback.evict(key);
}

/// One file listed in the published manifest.
class ManifestFile {
  const ManifestFile(this.path, this.sha256, this.size);
  final String path;
  final String sha256;
  final int size;
}

class ContentManifest {
  const ContentManifest({
    required this.schema,
    required this.version,
    required this.files,
    this.published,
  });
  final int schema;
  final String version;
  final DateTime? published;
  final List<ManifestFile> files;

  static final _safePath = RegExp(r'^[a-z0-9_]+(/[a-z0-9_]+)*\.json$');

  /// Reads the manifest; unsafe paths (`..`, absolute, odd characters) are
  /// dropped.
  static ContentManifest? parse(Map<String, dynamic> j) {
    final schema = j['schema'], version = j['version'], files = j['files'];
    if (schema is! int || version is! String || files is! Map) return null;
    return ContentManifest(
      schema: schema,
      version: version,
      published: DateTime.tryParse('${j['published'] ?? ''}'),
      files: [
        for (final MapEntry(:key, :value) in files.entries)
          if (key is String &&
              _safePath.hasMatch(key) &&
              value is Map &&
              value['sha256'] is String)
            ManifestFile(
              key,
              value['sha256'] as String,
              (value['size'] as int?) ?? 0,
            ),
      ],
    );
  }
}

enum ContentUpdateStatus {
  /// New content saved; screens should reload.
  updated,

  /// Already the newest content.
  upToDate,

  /// The published content needs a newer app (schema bump).
  needsAppUpdate,

  /// Offline, GitHub unreachable, or a download failed its checks.
  failed,
}

class ContentUpdateResult {
  const ContentUpdateResult(this.status, {this.changed = 0, this.version});
  final ContentUpdateStatus status;

  /// Files that changed in this update.
  final int changed;
  final String? version;
}

/// Checks a downloaded file before it is saved. Throws if it is unusable.
typedef ContentValidator = void Function(String path, Object? json);

/// Fetches the manifest and brings the [overlay] up to date with it.
class ContentUpdater {
  ContentUpdater(
    this.overlay, {
    AssetBundle? bundled,
    this.baseUrl = contentBaseUrl,
    this.validate,
    this.client,
  }) : bundled = bundled ?? rootBundle;

  final ContentOverlay overlay;

  /// The APK's own assets.
  final AssetBundle bundled;
  final String baseUrl;
  final ContentValidator? validate;

  /// For tests; a fresh client per check otherwise.
  final http.Client? client;

  /// SHA-256 of each bundled file, or null when this build has no such file.
  static final _bundledSha = <String, String?>{};

  Future<String?> _shaOfBundled(String path) async {
    if (_bundledSha.containsKey(path)) return _bundledSha[path];
    String? sha;
    try {
      final text = await bundled.loadString('$_assetPrefix$path', cache: false);
      sha = sha256.convert(utf8.encode(text)).toString();
    } catch (_) {
      sha = null; // A file this build does not use (e.g. a newer language).
    }
    return _bundledSha[path] = sha;
  }

  static Future<ContentUpdateResult>? _running;

  /// Runs one check; calls made while one is running share its result.
  Future<ContentUpdateResult> check() =>
      _running ??= _check().whenComplete(() => _running = null);

  Future<ContentUpdateResult> _check() async {
    final c = client ?? http.Client();
    try {
      final stamp = DateTime.now().millisecondsSinceEpoch;
      final r = await c
          .get(Uri.parse('${baseUrl}manifest.json?t=$stamp'))
          .timeout(const Duration(seconds: 15));
      if (r.statusCode != 200) {
        return const ContentUpdateResult(ContentUpdateStatus.failed);
      }
      final manifest = ContentManifest.parse(
        jsonDecode(utf8.decode(r.bodyBytes)) as Map<String, dynamic>,
      );
      if (manifest == null) {
        return const ContentUpdateResult(ContentUpdateStatus.failed);
      }
      if (manifest.schema > kContentSchema) {
        return ContentUpdateResult(
          ContentUpdateStatus.needsAppUpdate,
          version: manifest.version,
        );
      }

      final put = <String, ({String sha256, String text})>{};
      final remove = <String>[];
      for (final f in manifest.files) {
        final bundledSha = await _shaOfBundled(f.path);
        if (bundledSha == null) continue;
        if (f.sha256 == bundledSha) {
          // The APK already has this exact file: drop any saved copy.
          if (overlay.sha(f.path) != null) remove.add(f.path);
          continue;
        }
        if (f.sha256 == overlay.sha(f.path)) continue;

        final d = await c
            .get(Uri.parse('$baseUrl${f.path}?h=${f.sha256.substring(0, 12)}'))
            .timeout(const Duration(seconds: 30));
        if (d.statusCode != 200) {
          return const ContentUpdateResult(ContentUpdateStatus.failed);
        }
        if (sha256.convert(d.bodyBytes).toString() != f.sha256) {
          return const ContentUpdateResult(ContentUpdateStatus.failed);
        }
        final text = utf8.decode(d.bodyBytes);
        try {
          final json = jsonDecode(text);
          validate?.call(f.path, json);
        } catch (_) {
          return const ContentUpdateResult(ContentUpdateStatus.failed);
        }
        put[f.path] = (sha256: f.sha256, text: text);
      }

      if (put.isEmpty && remove.isEmpty) {
        if (overlay.version != manifest.version && overlay.fileCount > 0) {
          await overlay.apply(
            put: const {},
            remove: const [],
            version: manifest.version,
          );
        }
        return ContentUpdateResult(
          ContentUpdateStatus.upToDate,
          version: overlay.version,
        );
      }
      await overlay.apply(
        put: put,
        remove: remove,
        version: overlay.fileCount + put.length - remove.length > 0
            ? manifest.version
            : null,
      );
      return ContentUpdateResult(
        ContentUpdateStatus.updated,
        changed: put.length + remove.length,
        version: manifest.version,
      );
    } catch (_) {
      return const ContentUpdateResult(ContentUpdateStatus.failed);
    } finally {
      if (client == null) c.close();
    }
  }

  /// For tests.
  static void debugReset() {
    _bundledSha.clear();
    _running = null;
  }
}
