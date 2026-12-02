// Counts how long the app is open, so the owner can see how much 3Lang is
// used (Settings > Usage stats, admins only).
//
// What is sent: a random device id made on first start, the local day, the
// seconds the app was in front, how many times it was opened, the platform
// (web / android), the app version and the interface language. Signed-in
// devices are also linked to their account. Nothing else: no words, answers
// or progress. Learners can turn it off in Settings (meta `usage_opt_out`).
//
// Time is kept on the device per day (meta `usage_pending`) and sent about
// once a minute and when the app goes to the background, so it also works
// offline and catches up later. Without Supabase settings it does nothing.

import 'dart:async';

import 'package:flutter/foundation.dart';
import 'package:flutter/widgets.dart';
import 'package:supabase_flutter/supabase_flutter.dart';
import 'package:uuid/uuid.dart';

import '../../core/env.dart';
import '../../data/local/local_db.dart';
import '../../data/repositories/settings_repository.dart';

class UsageTracker {
  UsageTracker(this.db, this.client, {DateTime Function()? clock})
    : _clock = clock ?? DateTime.now;

  final LocalDb db;
  final SupabaseClient? client;
  final DateTime Function() _clock;

  static const optOutKey = 'usage_opt_out';
  static const deviceKey = 'device_id';
  static const pendingKey = 'usage_pending';

  /// The server adds at most this many seconds per call.
  static const maxSecondsPerCall = 900;

  AppLifecycleListener? _lifecycle;
  Timer? _timer;
  DateTime? _since;
  Future<void>? _sending;
  bool _enabled = false;

  Future<void> start() async {
    if (client == null) return;
    _enabled = await db.getMeta<bool>(optOutKey) != true;
    _lifecycle = AppLifecycleListener(
      onResume: () => _resume(countOpen: true),
      onHide: () => _pause(send: true),
    );
    _timer = Timer.periodic(const Duration(minutes: 1), (_) => tick());
    if (_enabled) await _resume(countOpen: true);
    unawaited(flush()); // also sends time left over from last time
  }

  /// Turns tracking on or off; turning it off drops time not yet sent.
  Future<void> setEnabled(bool on) async {
    await db.setMeta(optOutKey, !on);
    _enabled = on;
    if (on) {
      _since = _clock();
    } else {
      _since = null;
      await db.deleteMeta(pendingKey);
    }
  }

  Future<void> _resume({required bool countOpen}) async {
    if (!_enabled) return;
    _since = _clock();
    if (countOpen) await _add(_clock(), seconds: 0, opens: 1);
  }

  Future<void> _pause({required bool send}) async {
    await _bank();
    _since = null;
    if (send) await flush();
  }

  /// Banks the time since the last tick and sends what is pending.
  @visibleForTesting
  Future<void> tick() async {
    if (_since == null) return;
    await _bank();
    _since = _clock();
    await flush();
  }

  Future<void> _bank() async {
    final since = _since;
    if (since == null || !_enabled) return;
    final now = _clock();
    var seconds = now.difference(since).inSeconds;
    // A sleeping computer can leave the app "open" for hours: count at most
    // a few minutes between two ticks.
    if (seconds <= 0) return;
    if (seconds > 300) seconds = 60;
    await _add(now, seconds: seconds, opens: 0);
  }

  Future<void> _add(
    DateTime at, {
    required int seconds,
    required int opens,
  }) async {
    final pending = await _pending();
    final day = _day(at);
    final entry = pending[day] ?? {'s': 0, 'o': 0};
    pending[day] = {'s': entry['s']! + seconds, 'o': entry['o']! + opens};
    await _save(pending);
  }

  Future<Map<String, Map<String, int>>> _pending() async {
    final raw = await db.getMeta<Map>(pendingKey);
    return {
      for (final e in (raw ?? const {}).entries)
        e.key as String: {
          's': ((e.value as Map)['s'] as num?)?.toInt() ?? 0,
          'o': ((e.value as Map)['o'] as num?)?.toInt() ?? 0,
        },
    };
  }

  /// Sends pending time to the server. Safe to call often.
  Future<void> flush() =>
      _sending ??= _send().whenComplete(() => _sending = null);

  Future<void> _send() async {
    if (client == null || !_enabled) return;
    final pending = await _pending();
    if (pending.isEmpty) return;
    final device = await deviceId();
    final ui = await _uiLanguage();
    for (final day in pending.keys.toList()..sort()) {
      var seconds = pending[day]!['s']!;
      var opens = pending[day]!['o']!;
      while (seconds > 0 || opens > 0) {
        final chunk = seconds.clamp(0, maxSecondsPerCall);
        try {
          await client!.rpc(
            'track_usage',
            params: {
              'p_device': device,
              'p_day': day,
              'p_seconds': chunk,
              'p_opens': opens,
              'p_platform': platformName,
              'p_version': appVersion,
              'p_ui': ui,
            },
          );
        } catch (e) {
          debugPrint('usage: send failed: $e');
          return; // the rest stays pending for next time
        }
        // Take off only what was sent: time may have been added meanwhile.
        await _subtract(day, chunk, opens);
        seconds -= chunk;
        opens = 0;
      }
    }
  }

  Future<void> _subtract(String day, int seconds, int opens) async {
    final pending = await _pending();
    final cur = pending[day];
    if (cur == null) return;
    final s = cur['s']! - seconds;
    final o = cur['o']! - opens;
    if (s <= 0 && o <= 0) {
      pending.remove(day);
    } else {
      pending[day] = {'s': s < 0 ? 0 : s, 'o': o < 0 ? 0 : o};
    }
    await _save(pending);
  }

  Future<void> _save(Map<String, Map<String, int>> pending) => pending.isEmpty
      ? db.deleteMeta(pendingKey)
      : db.setMeta(pendingKey, pending);

  Future<String> deviceId() async {
    final saved = await db.getMeta<String>(deviceKey);
    if (saved != null) return saved;
    final id = const Uuid().v4();
    await db.setMeta(deviceKey, id);
    return id;
  }

  Future<String?> _uiLanguage() async {
    final row = await db.get(LocalDb.userSettings, SettingsRepository.key);
    return row?['ui_language'] as String?;
  }

  static String get platformName =>
      kIsWeb ? 'web' : defaultTargetPlatform.name.toLowerCase();

  static String _day(DateTime t) =>
      '${t.year.toString().padLeft(4, '0')}-'
      '${t.month.toString().padLeft(2, '0')}-'
      '${t.day.toString().padLeft(2, '0')}';

  void dispose() {
    _timer?.cancel();
    _lifecycle?.dispose();
  }
}

/// Shown on the stats page and sent with usage: "1.4.0 (build 23)".
String get appVersion => Env.buildNumber > 0
    ? '${Env.appVersion} (${Env.buildNumber})'
    : Env.appVersion;
