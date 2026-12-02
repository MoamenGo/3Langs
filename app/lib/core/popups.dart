// Every window in the app opens as the same "pop-up": a frosted glass card
// with a glowing rim in the theme's colours that springs in over a softly
// blurred page.
//
// - showPopDialog: dialogs (pops up from the middle with a little tilt).
// - showPopSheet: bottom sheets (a floating card that bounces up).
// - PopMenuButton: menus (a card that grows out of the button that opened
//   it, its rows sliding in one after another).

import 'dart:math' as math;
import 'dart:ui' show ImageFilter;

import 'package:material_ui/material_ui.dart';

import 'theme.dart';

/// The colours of the rim and glow: the theme's accent, its amber and the
/// third page glow, so each theme gets its own pop-up.
List<Color> popRimColors(BuildContext context) {
  final mx = context.mx;
  final g = Theme.of(context).extension<GlassColors>();
  return [mx.primary, mx.amber, g?.blobC ?? mx.primary, mx.primary];
}

/// A rounded rectangle whose outline is a gradient. Used as the shape of
/// dialogs so they match the other pop-ups.
class GlowBorder extends RoundedRectangleBorder {
  const GlowBorder({
    super.borderRadius = const BorderRadius.all(Radius.circular(24)),
    required this.colors,
    this.width = 1.4,
  });

  final List<Color> colors;
  final double width;

  @override
  ShapeBorder scale(double t) =>
      GlowBorder(borderRadius: borderRadius * t, colors: colors, width: width);

  @override
  void paint(Canvas canvas, Rect rect, {TextDirection? textDirection}) {
    final rr = borderRadius
        .resolve(textDirection)
        .toRRect(rect)
        .deflate(width / 2);
    canvas.drawRRect(
      rr,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = width
        ..shader = SweepGradient(
          colors: colors,
          transform: const GradientRotation(-math.pi / 3),
        ).createShader(rect),
    );
  }
}

/// The card every pop-up is drawn on.
class PopCard extends StatelessWidget {
  const PopCard({
    super.key,
    required this.child,
    this.radius = 24,
    this.padding = EdgeInsets.zero,
  });

  final Widget child;
  final double radius;
  final EdgeInsetsGeometry padding;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final dark = theme.brightness == Brightness.dark;
    final rim = popRimColors(context);
    final fill = theme.canvasColor;
    final clip = BorderRadius.circular(radius);
    return DecoratedBox(
      decoration: BoxDecoration(
        borderRadius: clip,
        boxShadow: [
          BoxShadow(
            color: rim.first.withValues(alpha: dark ? 0.35 : 0.22),
            blurRadius: 40,
            spreadRadius: -6,
            offset: const Offset(0, 18),
          ),
          BoxShadow(
            color: Colors.black.withValues(alpha: dark ? 0.4 : 0.08),
            blurRadius: 12,
            offset: const Offset(0, 4),
          ),
        ],
      ),
      child: ClipRRect(
        borderRadius: clip,
        child: BackdropFilter(
          filter: ImageFilter.blur(sigmaX: 22, sigmaY: 22),
          child: CustomPaint(
            foregroundPainter: _RimPainter(rim, radius),
            child: DecoratedBox(
              decoration: BoxDecoration(
                color: fill.withValues(alpha: dark ? 0.9 : 0.88),
              ),
              child: DecoratedBox(
                decoration: BoxDecoration(
                  gradient: RadialGradient(
                    center: AlignmentDirectional.topEnd.resolve(
                      Directionality.of(context),
                    ),
                    radius: 1.3,
                    colors: [
                      rim[1].withValues(alpha: dark ? 0.16 : 0.12),
                      rim.first.withValues(alpha: 0.04),
                      Colors.transparent,
                    ],
                    stops: const [0, 0.45, 1],
                  ),
                ),
                child: Material(
                  type: MaterialType.transparency,
                  child: Padding(padding: padding, child: child),
                ),
              ),
            ),
          ),
        ),
      ),
    );
  }
}

class _RimPainter extends CustomPainter {
  _RimPainter(this.colors, this.radius);
  final List<Color> colors;
  final double radius;

  @override
  void paint(Canvas canvas, Size size) => GlowBorder(
    borderRadius: BorderRadius.circular(radius),
    colors: colors,
  ).paint(canvas, Offset.zero & size);

  @override
  bool shouldRepaint(_RimPainter old) =>
      old.radius != radius || old.colors != colors;
}

/// Blurs and lightly dims the page behind a pop-up, following [animation].
/// Taps go through it to the route's barrier, so tapping outside closes.
Widget _backdrop(
  BuildContext context,
  Animation<double> animation,
  Widget child, {
  double blur = 8,
  double dim = 0.22,
}) {
  final dark = Theme.of(context).brightness == Brightness.dark;
  return Stack(
    fit: StackFit.expand,
    children: [
      IgnorePointer(
        child: AnimatedBuilder(
          animation: animation,
          builder: (_, _) {
            final t = Curves.easeOut.transform(animation.value);
            return BackdropFilter(
              filter: ImageFilter.blur(sigmaX: blur * t, sigmaY: blur * t),
              child: ColoredBox(
                color: (dark ? Colors.black : const Color(0xFF1A2430))
                    .withValues(alpha: dim * t),
              ),
            );
          },
        ),
      ),
      child,
    ],
  );
}

/// Opens [builder] (usually an AlertDialog) as a pop-up in the middle of
/// the screen. Same use as showDialog.
Future<T?> showPopDialog<T>({
  required BuildContext context,
  required WidgetBuilder builder,
  bool barrierDismissible = true,
}) {
  final nav = Navigator.of(context, rootNavigator: true);
  final themes = InheritedTheme.capture(from: context, to: nav.context);
  return showGeneralDialog<T>(
    context: context,
    useRootNavigator: true,
    barrierDismissible: barrierDismissible,
    barrierLabel: MaterialLocalizations.of(context).modalBarrierDismissLabel,
    barrierColor: Colors.transparent,
    transitionDuration: const Duration(milliseconds: 460),
    pageBuilder: (c, _, _) => themes.wrap(Builder(builder: builder)),
    transitionBuilder: (c, a, _, child) {
      final reverse = a.status == AnimationStatus.reverse;
      return _backdrop(
        c,
        a,
        AnimatedBuilder(
          animation: a,
          child: child,
          builder: (_, child) {
            final t = (reverse ? Curves.easeIn : Curves.easeOutBack).transform(
              a.value,
            );
            final scale = reverse ? 0.9 + 0.1 * t : 0.72 + 0.28 * t;
            final tilt = reverse ? 0.0 : (1 - t) * 0.5;
            return Opacity(
              opacity: Curves.easeOut.transform(
                (a.value * 1.6).clamp(0.0, 1.0),
              ),
              child: Transform(
                alignment: Alignment.center,
                transform: Matrix4.identity()
                  ..setEntry(3, 2, 0.0015)
                  ..rotateX(tilt)
                  ..scaleByDouble(scale, scale, 1, 1),
                child: child,
              ),
            );
          },
        ),
      );
    },
  );
}

/// Opens [builder] as a floating card that bounces up from the bottom.
/// Same use as showModalBottomSheet; swipe down or tap outside to close.
Future<T?> showPopSheet<T>({
  required BuildContext context,
  required WidgetBuilder builder,
}) {
  final nav = Navigator.of(context, rootNavigator: true);
  final themes = InheritedTheme.capture(from: context, to: nav.context);
  return showGeneralDialog<T>(
    context: context,
    useRootNavigator: true,
    barrierDismissible: true,
    barrierLabel: MaterialLocalizations.of(context).modalBarrierDismissLabel,
    barrierColor: Colors.transparent,
    transitionDuration: const Duration(milliseconds: 520),
    pageBuilder: (c, _, _) => themes.wrap(_PopSheet(builder: builder)),
    transitionBuilder: (c, a, _, child) => _backdrop(
      c,
      a,
      AnimatedBuilder(
        animation: a,
        child: child,
        builder: (_, child) {
          final reverse = a.status == AnimationStatus.reverse;
          final t = (reverse ? Curves.easeIn : Curves.easeOutBack).transform(
            a.value,
          );
          return FractionalTranslation(
            translation: Offset(0, (1 - t) * 0.6),
            child: Opacity(
              opacity: (a.value * 2).clamp(0.0, 1.0),
              child: Transform.scale(
                scale: 0.92 + 0.08 * t,
                alignment: Alignment.bottomCenter,
                child: child,
              ),
            ),
          );
        },
      ),
    ),
  );
}

class _PopSheet extends StatelessWidget {
  const _PopSheet({required this.builder});
  final WidgetBuilder builder;

  @override
  Widget build(BuildContext context) {
    final mq = MediaQuery.of(context);
    final rim = popRimColors(context);
    return Align(
      alignment: Alignment.bottomCenter,
      child: Padding(
        padding: EdgeInsets.fromLTRB(
          12,
          mq.padding.top + 24,
          12,
          12 + math.max(mq.viewInsets.bottom, mq.padding.bottom),
        ),
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 560),
          child: GestureDetector(
            onVerticalDragEnd: (d) {
              if ((d.primaryVelocity ?? 0) > 300) Navigator.maybePop(context);
            },
            child: PopCard(
              radius: 28,
              child: MediaQuery.removePadding(
                context: context,
                removeBottom: true,
                removeTop: true,
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    Center(
                      child: Container(
                        key: const Key('pop-sheet-handle'),
                        margin: const EdgeInsets.only(top: 10, bottom: 12),
                        width: 44,
                        height: 5,
                        decoration: BoxDecoration(
                          borderRadius: BorderRadius.circular(3),
                          gradient: LinearGradient(
                            colors: rim.take(3).toList(),
                          ),
                        ),
                      ),
                    ),
                    Flexible(child: builder(context)),
                  ],
                ),
              ),
            ),
          ),
        ),
      ),
    );
  }
}

/// One row of a [PopMenuButton], or a divider.
sealed class PopEntry<T> {
  const PopEntry();
}

class PopAction<T> extends PopEntry<T> {
  const PopAction({
    required this.value,
    required this.label,
    this.icon,
    this.danger = false,
    this.selected = false,
  });
  final T value;
  final String label;
  final IconData? icon;

  /// Red row, for delete.
  final bool danger;

  /// Shows a tick: the current choice of a filter menu.
  final bool selected;
}

class PopDivider<T> extends PopEntry<T> {
  const PopDivider();
}

/// The picked value, so a null value (like "every skill") still counts as
/// a choice and is not mistaken for closing the menu.
class _Picked<T> {
  const _Picked(this.value);
  final T value;
}

/// A menu button whose menu opens as a pop-up from the button.
class PopMenuButton<T> extends StatelessWidget {
  const PopMenuButton({
    super.key,
    required this.itemBuilder,
    required this.onSelected,
    this.icon,
    this.child,
    this.tooltip,
    this.padding = const EdgeInsets.all(8),
  });

  final List<PopEntry<T>> Function(BuildContext context) itemBuilder;
  final ValueChanged<T> onSelected;
  final Widget? icon;
  final Widget? child;
  final String? tooltip;
  final EdgeInsetsGeometry padding;

  Future<void> _open(BuildContext context) async {
    final box = context.findRenderObject()! as RenderBox;
    final nav = Navigator.of(context, rootNavigator: true);
    final overlay = nav.overlay!.context.findRenderObject()! as RenderBox;
    final anchor = Rect.fromPoints(
      box.localToGlobal(Offset.zero, ancestor: overlay),
      box.localToGlobal(box.size.bottomRight(Offset.zero), ancestor: overlay),
    );
    final items = itemBuilder(context);
    final picked = await _showPopMenu<T>(
      context: context,
      anchor: anchor,
      items: items,
    );
    if (picked != null) onSelected(picked.value);
  }

  @override
  Widget build(BuildContext context) {
    if (child != null) {
      return Tooltip(
        message: tooltip ?? '',
        child: InkWell(
          borderRadius: BorderRadius.circular(20),
          onTap: () => _open(context),
          child: child,
        ),
      );
    }
    return Builder(
      builder: (context) => IconButton(
        tooltip: tooltip,
        padding: padding,
        onPressed: () => _open(context),
        icon: icon ?? const Icon(Icons.more_vert),
      ),
    );
  }
}

/// Opens [items] as a pop-up menu next to [anchor] (in screen coordinates).
Future<_Picked<T>?> _showPopMenu<T>({
  required BuildContext context,
  required Rect anchor,
  required List<PopEntry<T>> items,
}) {
  final nav = Navigator.of(context, rootNavigator: true);
  final themes = InheritedTheme.capture(from: context, to: nav.context);
  final size = MediaQuery.sizeOf(context);
  final rtl = Directionality.of(context) == TextDirection.rtl;
  // Grow out of the corner nearest the button.
  final right = anchor.center.dx > size.width / 2;
  final below = anchor.center.dy < size.height * 0.6;
  final origin = Alignment(right ? 1 : -1, below ? -1 : 1);
  return showGeneralDialog<_Picked<T>>(
    context: context,
    useRootNavigator: true,
    barrierDismissible: true,
    barrierLabel: MaterialLocalizations.of(context).modalBarrierDismissLabel,
    barrierColor: Colors.transparent,
    transitionDuration: const Duration(milliseconds: 420),
    pageBuilder: (c, a, _) => themes.wrap(
      CustomSingleChildLayout(
        delegate: _MenuLayout(anchor, right: right, below: below),
        child: _MenuCard<T>(items: items, animation: a, rtl: rtl),
      ),
    ),
    transitionBuilder: (c, a, _, child) => _backdrop(
      c,
      a,
      AnimatedBuilder(
        animation: a,
        child: child,
        builder: (_, child) {
          final reverse = a.status == AnimationStatus.reverse;
          final t = (reverse ? Curves.easeIn : Curves.easeOutBack).transform(
            a.value,
          );
          return Opacity(
            opacity: (a.value * 2.2).clamp(0.0, 1.0),
            child: Transform.scale(
              scale: 0.4 + 0.6 * t,
              alignment: origin,
              origin: Offset.zero,
              child: child,
            ),
          );
        },
      ),
      blur: 3,
      dim: 0.1,
    ),
  );
}

class _MenuLayout extends SingleChildLayoutDelegate {
  _MenuLayout(this.anchor, {required this.right, required this.below});
  final Rect anchor;
  final bool right;
  final bool below;
  static const _margin = 12.0;
  static const _gap = 6.0;

  @override
  BoxConstraints getConstraintsForChild(BoxConstraints c) {
    final room = below
        ? c.maxHeight - anchor.bottom - _gap - _margin
        : anchor.top - _gap - _margin;
    return BoxConstraints(
      maxWidth: math.min(300, c.maxWidth - 2 * _margin),
      maxHeight: math.max(120, room),
    );
  }

  @override
  Offset getPositionForChild(Size size, Size child) {
    var x = right ? anchor.right - child.width : anchor.left;
    x = x.clamp(_margin, size.width - child.width - _margin);
    var y = below ? anchor.bottom + _gap : anchor.top - _gap - child.height;
    y = y.clamp(
      _margin,
      math.max(_margin, size.height - child.height - _margin),
    );
    return Offset(x, y);
  }

  @override
  bool shouldRelayout(_MenuLayout old) =>
      old.anchor != anchor || old.right != right || old.below != below;
}

class _MenuCard<T> extends StatelessWidget {
  const _MenuCard({
    required this.items,
    required this.animation,
    required this.rtl,
  });
  final List<PopEntry<T>> items;
  final Animation<double> animation;
  final bool rtl;

  @override
  Widget build(BuildContext context) {
    final rows = <Widget>[];
    var i = 0;
    for (final e in items) {
      switch (e) {
        case PopDivider<T>():
          rows.add(
            Padding(
              padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 4),
              child: Container(
                height: 1,
                decoration: BoxDecoration(
                  gradient: LinearGradient(
                    colors: [
                      Colors.transparent,
                      context.mx.rule,
                      Colors.transparent,
                    ],
                  ),
                ),
              ),
            ),
          );
        case PopAction<T>():
          rows.add(_stagger(i++, _MenuRow<T>(entry: e)));
      }
    }
    return IntrinsicWidth(
      stepWidth: 8,
      child: PopCard(
        radius: 22,
        padding: const EdgeInsets.symmetric(vertical: 8),
        child: SingleChildScrollView(
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: rows,
          ),
        ),
      ),
    );
  }

  Widget _stagger(int i, Widget child) {
    final start = math.min(0.1 + i * 0.07, 0.6);
    final a = CurvedAnimation(
      parent: animation,
      curve: Interval(start, math.min(start + 0.45, 1), curve: Curves.easeOut),
      reverseCurve: Curves.easeIn,
    );
    return AnimatedBuilder(
      animation: a,
      child: child,
      builder: (_, child) => Opacity(
        opacity: a.value,
        child: Transform.translate(
          offset: Offset((rtl ? -1 : 1) * 14 * (1 - a.value), 0),
          child: child,
        ),
      ),
    );
  }
}

class _MenuRow<T> extends StatelessWidget {
  const _MenuRow({required this.entry});
  final PopAction<T> entry;

  @override
  Widget build(BuildContext context) {
    final mx = context.mx;
    final theme = Theme.of(context);
    final tone = entry.danger ? theme.colorScheme.error : mx.primary;
    return InkWell(
      onTap: () => Navigator.of(context).pop(_Picked<T>(entry.value)),
      child: Padding(
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 7),
        child: Row(
          children: [
            Container(
              width: 34,
              height: 34,
              decoration: BoxDecoration(
                borderRadius: BorderRadius.circular(11),
                gradient: LinearGradient(
                  begin: Alignment.topLeft,
                  end: Alignment.bottomRight,
                  colors: [
                    tone.withValues(alpha: 0.2),
                    (entry.danger ? tone : mx.amber).withValues(alpha: 0.1),
                  ],
                ),
                border: Border.all(color: tone.withValues(alpha: 0.18)),
              ),
              child: Icon(
                entry.icon ?? Icons.circle_outlined,
                size: entry.icon == null ? 10 : 18,
                color: tone,
              ),
            ),
            const SizedBox(width: 12),
            Flexible(
              child: Text(
                entry.label,
                style: theme.textTheme.bodyMedium!.copyWith(
                  fontWeight: entry.selected
                      ? FontWeight.w700
                      : FontWeight.w600,
                  color: entry.danger ? tone : mx.ink,
                ),
              ),
            ),
            if (entry.selected) ...[
              const SizedBox(width: 10),
              Icon(Icons.check_rounded, size: 18, color: mx.primary),
            ],
            const SizedBox(width: 6),
          ],
        ),
      ),
    );
  }
}
