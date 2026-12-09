// The very first screen of a new install: what 3Lang is, in one look, before
// the learner picks languages on `/start`.

import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';
import 'package:material_ui/material_ui.dart';

import '../../core/bidi.dart';
import '../../core/providers.dart';
import '../../core/theme.dart';
import '../polyglot/ui.dart' show TrX, UiLanguageToggle;

class IntroScreen extends ConsumerWidget {
  const IntroScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final mx = context.mx;
    final t = Theme.of(context).textTheme;
    final canSignIn =
        ref.watch(supabaseProvider) != null &&
        ref.watch(authUserProvider).value == null;
    return Scaffold(
      body: SafeArea(
        child: Center(
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 560),
            child: ListView(
              padding: const EdgeInsets.fromLTRB(22, 12, 22, 28),
              children: [
                Row(
                  children: [
                    const StepDots(step: 1, of: 2),
                    const Spacer(),
                    const UiLanguageToggle(),
                  ],
                ),
                const SizedBox(height: 28),
                const Center(child: AppMark(size: 88)),
                const SizedBox(height: 18),
                Text(
                  '3Lang',
                  textAlign: TextAlign.center,
                  textDirection: TextDirection.ltr,
                  style: t.displaySmall?.copyWith(
                    fontWeight: FontWeight.w700,
                    color: mx.ink,
                  ),
                ),
                const SizedBox(height: 8),
                BidiText(
                  context.tr(
                    'Learn several languages at once, side by side.',
                    'اتعلّم كذا لغة في نفس الوقت، جنب بعض.',
                  ),
                  textAlign: TextAlign.center,
                  style: t.titleMedium?.copyWith(color: mx.muted),
                ),
                const SizedBox(height: 26),
                const _MatrixPreview(),
                const SizedBox(height: 22),
                _Feature(
                  icon: Icons.view_column_rounded,
                  color: mx.primary,
                  title: context.tr(
                    'One idea, every language',
                    'فكرة واحدة بكل لغاتك',
                  ),
                  body: context.tr(
                    'The Matrix shows the same sentence in each language, '
                        'so you see what is alike and what is not.',
                    'المصفوفة بتعرض نفس الجملة في كل لغة، فتشوف الشبه '
                        'والاختلاف بعينك.',
                  ),
                ),
                _Feature(
                  icon: Icons.event_available_rounded,
                  color: mx.amber,
                  title: context.tr('A plan for every day', 'خطة لكل يوم'),
                  body: context.tr(
                    'Tell us your time, we share it between your languages.',
                    'قولنا وقتك، وإحنا نقسمه على لغاتك.',
                  ),
                ),
                _Feature(
                  icon: Icons.school_rounded,
                  color: const Color(0xFF3B6EA8),
                  title: context.tr(
                    'A full course A0 to C1',
                    'منهج كامل من A0 لـ C1',
                  ),
                  body: context.tr(
                    'German, Dutch and Swedish, with sounds, grammar, '
                        'videos and a dictionary.',
                    'ألماني وهولندي وسويدي، فيه نطق وقواعد وفيديوهات '
                        'وقاموس.',
                  ),
                ),
                const SizedBox(height: 22),
                FilledButton(
                  key: const Key('intro-start'),
                  style: FilledButton.styleFrom(
                    minimumSize: const Size.fromHeight(56),
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(16),
                    ),
                  ),
                  onPressed: () => context.go('/start'),
                  child: Row(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      BidiText(
                        context.tr('Choose my languages', 'اختار لغاتي'),
                        style: t.titleMedium?.copyWith(color: Colors.white),
                      ),
                      const SizedBox(width: 10),
                      const Icon(Icons.arrow_forward_rounded),
                    ],
                  ),
                ),
                if (canSignIn)
                  Padding(
                    padding: const EdgeInsets.only(top: 8),
                    child: TextButton.icon(
                      key: const Key('intro-sign-in'),
                      onPressed: () => context.push('/sign-in'),
                      icon: const Icon(Icons.account_circle_outlined),
                      label: BidiText(
                        context.tr(
                          'Already have an account? Sign in',
                          'عندك حساب؟ سجّل دخول',
                        ),
                      ),
                    ),
                  ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

/// The app mark: a teal speech bubble with three language dots.
class AppMark extends StatelessWidget {
  const AppMark({super.key, this.size = 72});
  final double size;

  @override
  Widget build(BuildContext context) {
    final mx = context.mx;
    Widget dot(Color c) => Container(
      width: size * 0.13,
      height: size * 0.13,
      margin: EdgeInsets.symmetric(horizontal: size * 0.03),
      decoration: BoxDecoration(color: c, shape: BoxShape.circle),
    );
    return Container(
      width: size,
      height: size,
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(size * 0.28),
        gradient: LinearGradient(
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
          colors: [Color.lerp(mx.primary, Colors.white, 0.18)!, mx.primary],
        ),
        boxShadow: [
          BoxShadow(
            color: mx.primary.withValues(alpha: 0.35),
            blurRadius: size * 0.3,
            offset: Offset(0, size * 0.1),
          ),
        ],
      ),
      child: Stack(
        alignment: Alignment.center,
        children: [
          Icon(
            Icons.chat_bubble_rounded,
            color: Colors.white,
            size: size * 0.66,
          ),
          Padding(
            padding: EdgeInsets.only(bottom: size * 0.06),
            child: Row(
              mainAxisSize: MainAxisSize.min,
              textDirection: TextDirection.ltr,
              children: [
                dot(const Color(0xFFD9A400)),
                dot(const Color(0xFFE0632A)),
                dot(const Color(0xFF2F6DB5)),
              ],
            ),
          ),
        ],
      ),
    );
  }
}

/// "Step 1 of 2" as dots.
class StepDots extends StatelessWidget {
  const StepDots({super.key, required this.step, required this.of});
  final int step, of;

  @override
  Widget build(BuildContext context) {
    final mx = context.mx;
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        for (var i = 1; i <= of; i++)
          AnimatedContainer(
            duration: const Duration(milliseconds: 200),
            margin: const EdgeInsetsDirectional.only(end: 6),
            width: i == step ? 22 : 8,
            height: 8,
            decoration: BoxDecoration(
              color: i <= step ? mx.primary : mx.rule,
              borderRadius: BorderRadius.circular(99),
            ),
          ),
      ],
    );
  }
}

/// A small look at the Matrix: one sentence in three languages.
class _MatrixPreview extends StatelessWidget {
  const _MatrixPreview();

  @override
  Widget build(BuildContext context) {
    final mx = context.mx;
    final t = Theme.of(context).textTheme;
    const rows = [
      ('🇩🇪', 'Das Haus ist groß.', Color(0xFFD9A400)),
      ('🇳🇱', 'Het huis is groot.', Color(0xFFE0632A)),
      ('🇸🇪', 'Huset är stort.', Color(0xFF2F6DB5)),
    ];
    return Frosted(
      radius: 20,
      child: Container(
        padding: const EdgeInsets.fromLTRB(16, 14, 16, 14),
        decoration: BoxDecoration(
          color: mx.surface,
          borderRadius: BorderRadius.circular(20),
          border: Border.all(color: mx.rule),
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Row(
              children: [
                Icon(Icons.grid_view_rounded, size: 16, color: mx.primary),
                const SizedBox(width: 6),
                Expanded(
                  child: BidiText(
                    context.tr('“The house is big”', 'البيت كبير'),
                    style: t.titleSmall?.copyWith(color: mx.primary),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 10),
            for (final (flag, text, color) in rows)
              Container(
                margin: const EdgeInsets.only(bottom: 8),
                padding: const EdgeInsets.symmetric(
                  horizontal: 12,
                  vertical: 9,
                ),
                decoration: BoxDecoration(
                  color: color.withValues(alpha: 0.08),
                  borderRadius: BorderRadius.circular(12),
                  // The sentences read left to right, so the stripe is on the left.
                  border: Border(left: BorderSide(color: color, width: 3)),
                ),
                child: Row(
                  textDirection: TextDirection.ltr,
                  children: [
                    Text(flag, style: const TextStyle(fontSize: 18)),
                    const SizedBox(width: 10),
                    Expanded(
                      child: Text(
                        text,
                        textDirection: TextDirection.ltr,
                        style: t.titleMedium?.copyWith(
                          fontFamily: kUiFont,
                          fontWeight: FontWeight.w600,
                        ),
                      ),
                    ),
                  ],
                ),
              ),
          ],
        ),
      ),
    );
  }
}

class _Feature extends StatelessWidget {
  const _Feature({
    required this.icon,
    required this.color,
    required this.title,
    required this.body,
  });
  final IconData icon;
  final Color color;
  final String title, body;

  @override
  Widget build(BuildContext context) {
    final t = Theme.of(context).textTheme;
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 8),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Container(
            width: 42,
            height: 42,
            decoration: BoxDecoration(
              color: color.withValues(alpha: 0.14),
              borderRadius: BorderRadius.circular(12),
            ),
            child: Icon(icon, color: color, size: 22),
          ),
          const SizedBox(width: 14),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                BidiText(title, style: t.titleSmall),
                const SizedBox(height: 2),
                BidiText(
                  body,
                  style: t.bodySmall?.copyWith(color: context.mx.muted),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
