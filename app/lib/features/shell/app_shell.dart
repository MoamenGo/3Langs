import 'package:go_router/go_router.dart';
import 'package:material_ui/material_ui.dart';

import '../../core/theme.dart';
import '../../core/widgets.dart';
import '../../core/bidi.dart';
import '../polyglot/ui.dart' show TrX;
import '../../core/popups.dart';

/// Branch indexes, in the order of the router's shell branches.
abstract final class Tabs {
  static const matrix = 0;
  static const today = 1;
  static const course = 2;
  static const practice = 3;
  static const progress = 4;
  static const notebook = 5;
  static const dictionary = 6;
  static const resources = 7;

  /// The guided course (Today, Course, Practice, Progress) sits under one
  /// "Study" item on phones.
  static const study = {today, course, practice, progress};
}

/// Bottom navigation on phones, a side rail on wide screens (web, tablets).
class AppShell extends StatelessWidget {
  const AppShell({super.key, required this.shell});
  final StatefulNavigationShell shell;

  @override
  Widget build(BuildContext context) {
    final l = context.l10n;
    final mx = context.mx;
    final items = <(int, IconData, IconData, String)>[
      (
        Tabs.matrix,
        Icons.grid_view_outlined,
        Icons.grid_view_rounded,
        context.tr('Matrix', 'المصفوفة'),
      ),
      (Tabs.today, Icons.today_outlined, Icons.today, l.navToday),
      (Tabs.course, Icons.school_outlined, Icons.school, l.navCourse),
      (
        Tabs.practice,
        Icons.fitness_center_outlined,
        Icons.fitness_center,
        l.navPractice,
      ),
      (Tabs.progress, Icons.insights_outlined, Icons.insights, l.navProgress),
      (
        Tabs.notebook,
        Icons.edit_calendar_outlined,
        Icons.edit_calendar,
        context.tr('Notebook', 'المذكرة'),
      ),
      (
        Tabs.dictionary,
        Icons.menu_book_outlined,
        Icons.menu_book,
        context.tr('Dictionary', 'القاموس'),
      ),
      (
        Tabs.resources,
        Icons.local_library_outlined,
        Icons.local_library,
        context.tr('Free Hub', 'المصادر'),
      ),
    ];
    void go(int i) =>
        shell.goBranch(i, initialLocation: i == shell.currentIndex);

    final wide = MediaQuery.sizeOf(context).width >= 840;
    if (wide) {
      return Scaffold(
        body: Row(
          children: [
            Frosted(
              radius: 0,
              child: DecoratedBox(
                decoration: BoxDecoration(
                  color: mx.surface,
                  border: BorderDirectional(end: BorderSide(color: mx.rule)),
                ),
                child: LayoutBuilder(
                  builder: (context, c) => SingleChildScrollView(
                    child: ConstrainedBox(
                      constraints: BoxConstraints(minHeight: c.maxHeight),
                      child: IntrinsicHeight(
                        child: NavigationRail(
                          selectedIndex: shell.currentIndex,
                          onDestinationSelected: go,
                          labelType: NavigationRailLabelType.all,
                          minWidth: 84,
                          leading: Padding(
                            padding: const EdgeInsets.symmetric(vertical: 12),
                            child: BidiText(
                              l.appTitle,
                              style: Theme.of(context).textTheme.titleLarge!
                                  .copyWith(color: mx.primary),
                            ),
                          ),
                          destinations: [
                            for (final (_, icon, selected, label) in items)
                              NavigationRailDestination(
                                icon: Icon(icon),
                                selectedIcon: Icon(selected),
                                label: BidiText(label),
                              ),
                          ],
                        ),
                      ),
                    ),
                  ),
                ),
              ),
            ),
            Expanded(child: shell),
          ],
        ),
      );
    }

    // Phones: Matrix, Study (sheet), Notebook, Dictionary, Free Hub.
    final bar = [
      items[0],
      (-1, Icons.school_outlined, Icons.school, context.tr('Study', 'الدراسة')),
      items[5],
      items[6],
      items[7],
    ];
    final current = shell.currentIndex;
    final selected = Tabs.study.contains(current)
        ? 1
        : bar.indexWhere((b) => b.$1 == current).clamp(0, bar.length - 1);
    return Scaffold(
      body: shell,
      bottomNavigationBar: Frosted(
        radius: 0,
        child: DecoratedBox(
          decoration: BoxDecoration(
            border: Border(top: BorderSide(color: mx.rule)),
          ),
          child: NavigationBar(
            selectedIndex: selected,
            labelBehavior: NavigationDestinationLabelBehavior.alwaysShow,
            onDestinationSelected: (i) {
              final target = bar[i].$1;
              if (target >= 0) {
                go(target);
                return;
              }
              _showStudySheet(context, items, go, current);
            },
            destinations: [
              for (final (_, icon, sel, label) in bar)
                NavigationDestination(
                  icon: Icon(icon),
                  selectedIcon: Icon(sel),
                  label: label,
                ),
            ],
          ),
        ),
      ),
    );
  }

  void _showStudySheet(
    BuildContext context,
    List<(int, IconData, IconData, String)> items,
    void Function(int) go,
    int current,
  ) {
    showPopSheet<void>(
      context: context,
      builder: (c) => _StudySheet(
        items: [
          for (final it in items)
            if (Tabs.study.contains(it.$1)) it,
        ],
        current: current,
        onPick: (i) {
          Navigator.pop(c);
          go(i);
        },
      ),
    );
  }
}

/// The "Study" pop-up: one colourful tile per guided-course page, popping
/// in one after another.
class _StudySheet extends StatefulWidget {
  const _StudySheet({
    required this.items,
    required this.current,
    required this.onPick,
  });
  final List<(int, IconData, IconData, String)> items;
  final int current;
  final void Function(int) onPick;

  @override
  State<_StudySheet> createState() => _StudySheetState();
}

class _StudySheetState extends State<_StudySheet>
    with SingleTickerProviderStateMixin {
  late final _intro = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 700),
  )..forward();

  @override
  void dispose() {
    _intro.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final mx = context.mx;
    final tones = [
      mx.primary,
      mx.amber,
      Color.lerp(mx.primary, const Color(0xFF5B5BD6), 0.55)!,
      Color.lerp(mx.amber, const Color(0xFFD6457A), 0.5)!,
    ];
    final text = Theme.of(context).textTheme;
    return Padding(
      padding: const EdgeInsets.fromLTRB(16, 0, 16, 16),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Padding(
            padding: const EdgeInsetsDirectional.only(start: 4, bottom: 12),
            child: Text(context.tr('Study', 'الدراسة'), style: text.titleLarge),
          ),
          GridView.count(
            crossAxisCount: 2,
            shrinkWrap: true,
            physics: const NeverScrollableScrollPhysics(),
            mainAxisSpacing: 12,
            crossAxisSpacing: 12,
            childAspectRatio: 1.35,
            children: [
              for (final (n, (i, icon, sel, label)) in widget.items.indexed)
                _pop(
                  n,
                  _StudyTile(
                    key: Key('study-$i'),
                    icon: i == widget.current ? sel : icon,
                    label: label,
                    selected: i == widget.current,
                    tone: tones[n % tones.length],
                    onTap: () => widget.onPick(i),
                  ),
                ),
            ],
          ),
        ],
      ),
    );
  }

  Widget _pop(int n, Widget child) {
    final start = (0.12 * n).clamp(0.0, 0.5);
    final a = CurvedAnimation(
      parent: _intro,
      curve: Interval(start, start + 0.5, curve: Curves.easeOutBack),
    );
    return AnimatedBuilder(
      animation: a,
      child: child,
      builder: (_, child) => Opacity(
        opacity: a.value.clamp(0.0, 1.0),
        child: Transform.scale(scale: 0.6 + 0.4 * a.value, child: child),
      ),
    );
  }
}

class _StudyTile extends StatelessWidget {
  const _StudyTile({
    super.key,
    required this.icon,
    required this.label,
    required this.selected,
    required this.tone,
    required this.onTap,
  });
  final IconData icon;
  final String label;
  final bool selected;
  final Color tone;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final mx = context.mx;
    final radius = BorderRadius.circular(20);
    return Material(
      type: MaterialType.transparency,
      child: InkWell(
        borderRadius: radius,
        onTap: onTap,
        child: Ink(
          decoration: BoxDecoration(
            borderRadius: radius,
            gradient: LinearGradient(
              begin: AlignmentDirectional.topStart,
              end: AlignmentDirectional.bottomEnd,
              colors: [
                tone.withValues(alpha: selected ? 0.3 : 0.16),
                tone.withValues(alpha: 0.04),
              ],
            ),
            border: Border.all(
              color: tone.withValues(alpha: selected ? 0.7 : 0.25),
              width: selected ? 1.6 : 1,
            ),
          ),
          child: Padding(
            padding: const EdgeInsets.all(14),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Container(
                  width: 44,
                  height: 44,
                  decoration: BoxDecoration(
                    shape: BoxShape.circle,
                    gradient: LinearGradient(
                      begin: Alignment.topLeft,
                      end: Alignment.bottomRight,
                      colors: [tone, Color.lerp(tone, mx.amber, 0.45)!],
                    ),
                    boxShadow: [
                      BoxShadow(
                        color: tone.withValues(alpha: 0.4),
                        blurRadius: 14,
                        offset: const Offset(0, 6),
                      ),
                    ],
                  ),
                  child: Icon(icon, color: Colors.white, size: 22),
                ),
                Row(
                  children: [
                    Expanded(
                      child: BidiText(
                        label,
                        style: Theme.of(context).textTheme.titleMedium,
                      ),
                    ),
                    if (selected)
                      Icon(Icons.check_circle, size: 18, color: tone),
                  ],
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
