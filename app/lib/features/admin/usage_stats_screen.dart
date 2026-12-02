// Usage stats for the app owner: devices, accounts, active learners and
// minutes, from `admin_usage_summary()` in Supabase. Only accounts listed in
// the `app_admins` table can load it; Settings shows the entry only to them.

import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:material_ui/material_ui.dart';

import '../../core/bidi.dart';
import '../../core/providers.dart';
import '../../core/theme.dart';
import '../polyglot/ui.dart' show TrX;

final usageSummaryProvider = FutureProvider.autoDispose<UsageSummary>((
  ref,
) async {
  final client = ref.watch(supabaseProvider);
  if (client == null) throw StateError('no server');
  // "Today" is counted in Cairo time (the server's default).
  final raw = await client.rpc('admin_usage_summary');
  return UsageSummary(Map<String, Object?>.from(raw as Map));
});

class UsageSummary {
  UsageSummary(this.json);
  final Map<String, Object?> json;

  int n(String key) => (json[key] as num?)?.toInt() ?? 0;

  List<Map<String, Object?>> list(String key) => [
    for (final e in (json[key] as List? ?? const []))
      Map<String, Object?>.from(e as Map),
  ];
}

class UsageStatsScreen extends ConsumerWidget {
  const UsageStatsScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final data = ref.watch(usageSummaryProvider);
    return Scaffold(
      appBar: AppBar(
        title: BidiText(context.tr('Usage stats', 'إحصائيات الاستخدام')),
        actions: [
          IconButton(
            tooltip: context.tr('Refresh', 'تحديث'),
            icon: const Icon(Icons.refresh),
            onPressed: () => ref.invalidate(usageSummaryProvider),
          ),
        ],
      ),
      body: data.when(
        loading: () => const Center(child: CircularProgressIndicator()),
        error: (e, _) => Center(
          child: Padding(
            padding: const EdgeInsets.all(24),
            child: BidiText(
              context.tr(
                'Could not load the stats. Only admin accounts can see them.\n$e',
                'مقدرتش أجيب الإحصائيات. الحسابات الأدمن بس اللي تشوفها.\n$e',
              ),
              textAlign: TextAlign.center,
            ),
          ),
        ),
        data: (s) => RefreshIndicator(
          onRefresh: () => ref.refresh(usageSummaryProvider.future),
          child: _StatsBody(s),
        ),
      ),
    );
  }
}

class _StatsBody extends StatelessWidget {
  const _StatsBody(this.s);
  final UsageSummary s;

  String _minutes(BuildContext context, int m) {
    if (m < 60) return context.tr('$m min', '$m دقيقة');
    final h = m ~/ 60, r = m % 60;
    return context.tr('${h}h ${r}m', '$h س $r د');
  }

  @override
  Widget build(BuildContext context) {
    final t = Theme.of(context).textTheme;
    Widget head(String en, String ar) => Padding(
      padding: const EdgeInsets.fromLTRB(4, 20, 4, 8),
      child: BidiText(context.tr(en, ar), style: t.titleMedium),
    );
    final daily = s.list('daily');
    final accounts = s.list('accounts');
    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        BidiText(
          context.tr(
            'Every device that opens the app counts, signed in or not. '
                'Minutes = time the app was open on screen.',
            'كل جهاز بيفتح التطبيق بيتحسب، عامل حساب أو لأ. '
                'الدقايق = الوقت اللي التطبيق كان مفتوح فيه قدام المستخدم.',
          ),
          style: TextStyle(color: context.mx.muted),
        ),
        head('People', 'المستخدمين'),
        _TileGrid(
          tiles: [
            _Kpi(
              context.tr('Active today', 'نشطين النهارده'),
              '${s.n('active_today')}',
            ),
            _Kpi(
              context.tr('Active, last 7 days', 'نشطين آخر 7 أيام'),
              '${s.n('active_7d')}',
            ),
            _Kpi(
              context.tr('Active, last 30 days', 'نشطين آخر 30 يوم'),
              '${s.n('active_30d')}',
            ),
            _Kpi(
              context.tr('Devices ever', 'كل الأجهزة'),
              '${s.n('devices_total')}',
            ),
            _Kpi(
              context.tr('Accounts', 'الحسابات'),
              '${s.n('accounts_total')}',
              note: context.tr(
                '+${s.n('accounts_new_7d')} this week',
                '+${s.n('accounts_new_7d')} الأسبوع ده',
              ),
            ),
            _Kpi(
              context.tr('Accounts active, 7 days', 'حسابات نشطة آخر 7 أيام'),
              '${s.n('accounts_active_7d')}',
            ),
          ],
        ),
        head('Time in the app', 'الوقت جوه التطبيق'),
        _TileGrid(
          tiles: [
            _Kpi(
              context.tr('Today', 'النهارده'),
              _minutes(context, s.n('minutes_today')),
            ),
            _Kpi(
              context.tr('Last 7 days', 'آخر 7 أيام'),
              _minutes(context, s.n('minutes_7d')),
            ),
            _Kpi(
              context.tr('Last 30 days', 'آخر 30 يوم'),
              _minutes(context, s.n('minutes_30d')),
            ),
            _Kpi(
              context.tr('All time', 'من الأول'),
              _minutes(context, s.n('minutes_total')),
            ),
          ],
        ),
        head(
          'Active devices per day (30 days)',
          'الأجهزة النشطة كل يوم (30 يوم)',
        ),
        _Bars(
          values: [for (final d in daily) (d['devices'] as num?)?.toInt() ?? 0],
          labels: [for (final d in daily) '${d['day']}'.substring(8, 10)],
          color: context.mx.primary,
        ),
        head('Minutes per day (30 days)', 'الدقايق كل يوم (30 يوم)'),
        _Bars(
          values: [for (final d in daily) (d['minutes'] as num?)?.toInt() ?? 0],
          labels: [for (final d in daily) '${d['day']}'.substring(8, 10)],
          color: context.mx.amber,
        ),
        head('Platforms (30 days)', 'المنصات (30 يوم)'),
        _Shares(
          rows: [
            for (final p in s.list('platforms'))
              (
                _platformName(context, '${p['platform']}'),
                (p['devices'] as num).toInt(),
              ),
          ],
        ),
        head('App versions in use', 'النسخ المستخدمة'),
        _Shares(
          ltr: true,
          rows: [
            for (final v in s.list('versions'))
              ('${v['version']}', (v['devices'] as num).toInt()),
          ],
        ),
        head('Accounts', 'الحسابات'),
        if (accounts.isEmpty)
          BidiText(context.tr('No accounts yet.', 'لسه مفيش حسابات.'))
        else
          for (final a in accounts)
            _AccountRow(a, minutes: (m) => _minutes(context, m)),
        const SizedBox(height: 24),
      ],
    );
  }

  static String _platformName(BuildContext context, String p) => switch (p) {
    'web' => context.tr('Web (browser)', 'ويب (متصفح)'),
    'android' => 'Android',
    'ios' => 'iPhone',
    _ => p,
  };
}

class _Kpi {
  const _Kpi(this.label, this.value, {this.note});
  final String label;
  final String value;
  final String? note;
}

class _TileGrid extends StatelessWidget {
  const _TileGrid({required this.tiles});
  final List<_Kpi> tiles;

  @override
  Widget build(BuildContext context) {
    final mx = context.mx;
    return LayoutBuilder(
      builder: (context, c) {
        final cols = c.maxWidth > 700 ? 4 : (c.maxWidth > 340 ? 2 : 1);
        final w = (c.maxWidth - (cols - 1) * 10) / cols;
        return Wrap(
          spacing: 10,
          runSpacing: 10,
          children: [
            for (final k in tiles)
              SizedBox(
                width: w,
                child: Glass(
                  radius: 14,
                  padding: const EdgeInsets.all(14),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      BidiText(
                        k.label,
                        style: TextStyle(color: mx.muted, fontSize: 13),
                        maxLines: 2,
                      ),
                      const SizedBox(height: 6),
                      BidiText(
                        k.value,
                        style: Theme.of(context).textTheme.headlineSmall
                            ?.copyWith(fontWeight: FontWeight.w700),
                      ),
                      if (k.note != null)
                        BidiText(
                          k.note!,
                          style: TextStyle(color: mx.primary, fontSize: 12),
                        ),
                    ],
                  ),
                ),
              ),
          ],
        );
      },
    );
  }
}

/// A plain bar chart: one bar per day, the highest value labelled.
class _Bars extends StatelessWidget {
  const _Bars({
    required this.values,
    required this.labels,
    required this.color,
  });
  final List<int> values;
  final List<String> labels;
  final Color color;

  @override
  Widget build(BuildContext context) {
    final mx = context.mx;
    final top = values.fold<int>(0, (a, b) => b > a ? b : a);
    return Glass(
      radius: 14,
      padding: const EdgeInsets.fromLTRB(12, 12, 12, 8),
      child: Directionality(
        textDirection: TextDirection.ltr, // time runs left to right
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            BidiText(
              context.tr('Highest: $top', 'الأعلى: $top'),
              style: TextStyle(color: mx.muted, fontSize: 12),
            ),
            const SizedBox(height: 8),
            SizedBox(
              height: 110,
              child: Row(
                crossAxisAlignment: CrossAxisAlignment.end,
                children: [
                  for (var i = 0; i < values.length; i++)
                    Expanded(
                      child: Tooltip(
                        message: '${labels[i]}: ${values[i]}',
                        child: Padding(
                          padding: const EdgeInsets.symmetric(horizontal: 1.5),
                          child: Container(
                            height: top == 0 ? 2 : 2 + 106 * values[i] / top,
                            decoration: BoxDecoration(
                              color: i == values.length - 1
                                  ? color
                                  : color.withValues(alpha: 0.55),
                              borderRadius: const BorderRadius.vertical(
                                top: Radius.circular(3),
                              ),
                            ),
                          ),
                        ),
                      ),
                    ),
                ],
              ),
            ),
            const SizedBox(height: 4),
            Row(
              children: [
                for (var i = 0; i < labels.length; i++)
                  Expanded(
                    child: SizedBox(
                      height: 14,
                      child: OverflowBox(
                        maxWidth: 40,
                        child: Text(
                          i % 5 == 4 || i == labels.length - 1 ? labels[i] : '',
                          textAlign: TextAlign.center,
                          softWrap: false,
                          style: TextStyle(color: mx.muted, fontSize: 10),
                        ),
                      ),
                    ),
                  ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}

class _Shares extends StatelessWidget {
  const _Shares({required this.rows, this.ltr = false});
  final List<(String, int)> rows;

  /// Labels like "1.4.0 (23)" that must read left to right.
  final bool ltr;

  @override
  Widget build(BuildContext context) {
    final mx = context.mx;
    final total = rows.fold<int>(0, (a, r) => a + r.$2);
    if (rows.isEmpty) {
      return BidiText(context.tr('No data yet.', 'لسه مفيش بيانات.'));
    }
    return Glass(
      radius: 14,
      padding: const EdgeInsets.all(12),
      child: Column(
        children: [
          for (final r in rows)
            Padding(
              padding: const EdgeInsets.symmetric(vertical: 5),
              child: Row(
                children: [
                  SizedBox(
                    width: 120,
                    child: Align(
                      alignment: AlignmentDirectional.centerStart,
                      child: BidiText(
                        r.$1,
                        maxLines: 1,
                        textDirection: ltr ? TextDirection.ltr : null,
                        textAlign: TextAlign.start,
                      ),
                    ),
                  ),
                  Expanded(
                    child: ClipRRect(
                      borderRadius: BorderRadius.circular(4),
                      child: LinearProgressIndicator(
                        value: total == 0 ? 0 : r.$2 / total,
                        minHeight: 10,
                        color: mx.primary,
                        backgroundColor: mx.rule,
                      ),
                    ),
                  ),
                  SizedBox(
                    width: 44,
                    child: Text('${r.$2}', textAlign: TextAlign.end),
                  ),
                ],
              ),
            ),
        ],
      ),
    );
  }
}

class _AccountRow extends StatelessWidget {
  const _AccountRow(this.a, {required this.minutes});
  final Map<String, Object?> a;
  final String Function(int) minutes;

  @override
  Widget build(BuildContext context) {
    final mx = context.mx;
    final last = a['last_day'] as String?;
    final m30 = (a['minutes_30d'] as num?)?.toInt() ?? 0;
    final days = (a['days_30d'] as num?)?.toInt() ?? 0;
    return Padding(
      padding: const EdgeInsets.only(bottom: 8),
      child: Glass(
        radius: 12,
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 10),
        child: Row(
          children: [
            Icon(Icons.person_outline, color: mx.primary),
            const SizedBox(width: 10),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    '${a['email'] ?? '?'}',
                    textDirection: TextDirection.ltr,
                    overflow: TextOverflow.ellipsis,
                    style: const TextStyle(fontWeight: FontWeight.w600),
                  ),
                  BidiText(
                    last == null
                        ? context.tr(
                            'Joined ${a['joined']}, not used yet',
                            'اشترك ${a['joined']}، لسه مستخدمش',
                          )
                        : context.tr(
                            'Last used $last · $days days in 30',
                            'آخر استخدام $last · $days يوم من 30',
                          ),
                    style: TextStyle(color: mx.muted, fontSize: 12),
                  ),
                ],
              ),
            ),
            BidiText(
              minutes(m30),
              style: TextStyle(color: mx.primary, fontWeight: FontWeight.w700),
            ),
          ],
        ),
      ),
    );
  }
}
