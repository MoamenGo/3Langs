import 'package:flutter/foundation.dart' show kIsWeb;
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:material_ui/material_ui.dart';

import '../../core/bidi.dart';
import '../../core/providers.dart';
import '../../core/theme.dart';
import '../../services/update/content_update.dart';
import '../../services/update/app_update.dart';
import '../polyglot/ui.dart' show TrX;
import '../../core/popups.dart';

/// "Check for updates": first brings lessons, words and videos up to date
/// from the repo inside the app (no reinstall). Then, on Android, looks for a
/// new APK, which is only needed when the app's code or look changed.
class UpdateTile extends ConsumerStatefulWidget {
  const UpdateTile({super.key});

  @override
  ConsumerState<UpdateTile> createState() => _UpdateTileState();
}

class _UpdateTileState extends ConsumerState<UpdateTile> {
  bool _busy = false;

  Future<void> _check() async {
    setState(() => _busy = true);
    final content = await updateContent(ref);
    if (!mounted) return;
    final contentMsg = switch (content.status) {
      ContentUpdateStatus.updated => context.tr(
        'New lessons downloaded and updated in the app '
            '(${content.changed} files). No reinstall needed.',
        'نزل محتوى جديد واتحدّث جوه التطبيق (${content.changed} ملف). '
            'من غير ما تثبّت حاجة.',
      ),
      ContentUpdateStatus.upToDate => context.tr(
        'Lessons are up to date.',
        'الدروس محدّثة.',
      ),
      ContentUpdateStatus.needsAppUpdate => context.tr(
        'New lessons need a newer app version.',
        'في دروس جديدة محتاجة نسخة أحدث من التطبيق.',
      ),
      ContentUpdateStatus.failed => null,
    };

    if (kIsWeb) {
      // The site itself: load its newest version (lessons are already saved).
      if (contentMsg != null) _snack(contentMsg);
      if (content.status != ContentUpdateStatus.updated) {
        await installUpdate(null);
      }
      if (mounted) setState(() => _busy = false);
      return;
    }

    final latest = await fetchLatestBuild();
    if (!mounted) return;
    setState(() => _busy = false);
    if (latest == null) {
      _snack(
        contentMsg ??
            context.tr(
              'Could not check now. Try again when online.',
              'مقدرناش نتحقق دلوقتي. جرّب تاني وانت متصل بالإنترنت.',
            ),
      );
      return;
    }
    if (!latest.isNewer) {
      final appMsg = context.tr(
        'The app is the latest version (build $currentBuild).',
        'التطبيق أحدث نسخة (بناء $currentBuild).',
      );
      _snack(contentMsg == null ? appMsg : '$contentMsg\n$appMsg');
      return;
    }
    if (contentMsg != null) _snack(contentMsg);
    await showUpdateDialog(context, latest);
  }

  void _snack(String text) =>
      ScaffoldMessenger.of(context)
          .showSnackBar(SnackBar(content: BidiText(text)));

  @override
  Widget build(BuildContext context) {
    final mx = context.mx;
    ref.watch(contentRevisionProvider);
    final version = ref.watch(contentOverlayProvider).version;
    final contentLine = version == null
        ? context.tr(
            'Lessons: as shipped with the app.',
            'الدروس: زي ما نزلت مع التطبيق.',
          )
        : context.tr(
            'Lessons: updated in the app (version $version).',
            'الدروس: اتحدّثت جوه التطبيق (نسخة $version).',
          );
    return ListTile(
      key: const Key('check-updates'),
      leading: Icon(Icons.system_update_outlined, color: mx.primary),
      title: BidiText(
        kIsWeb
            ? context.tr('Get the latest version', 'هات أحدث نسخة')
            : context.tr('Check for updates', 'تحقق من التحديثات'),
      ),
      subtitle: BidiText(
        kIsWeb
            ? context.tr(
                'New lessons update inside the app. Your data stays.\n'
                    '$contentLine',
                'الدروس الجديدة بتتحدث جوه التطبيق. بياناتك بتفضل.\n'
                    '$contentLine',
              )
            : context.tr(
                'New lessons update inside the app by themselves. Only a '
                    'change to the app itself needs installing (over the '
                    'app, data kept). App: build $currentBuild.\n'
                    '$contentLine',
                'الدروس والكلمات الجديدة بتتحدث جوه التطبيق لوحدها. التثبيت '
                    'بس لو التطبيق نفسه اتغيّر (فوق التطبيق وبياناتك بتفضل). '
                    'التطبيق: بناء $currentBuild.\n$contentLine',
              ),
      ),
      trailing: _busy
          ? const SizedBox.square(
              dimension: 20,
              child: CircularProgressIndicator(strokeWidth: 2),
            )
          : const Icon(Icons.chevron_right),
      onTap: _busy ? null : _check,
    );
  }
}

/// Offers the new build: downloading it and opening the file installs it
/// over the current app.
Future<void> showUpdateDialog(BuildContext context, LatestBuild latest) =>
    showPopDialog<void>(
      context: context,
      builder: (c) => AlertDialog(
        icon: const Icon(Icons.system_update, size: 36),
        title: BidiText(c.tr('Update available', 'في تحديث جديد')),
        content: BidiText(
          c.tr(
            'Build ${latest.build} is ready (you have $currentBuild). '
                'Tap Update, then open the downloaded file and tap Update '
                'to install it over the app. Your progress is kept.',
            'البناء ${latest.build} جاهز (عندك $currentBuild). اضغط '
                'تحديث، وبعدين افتح الملف اللي اتحمّل واضغط تحديث عشان '
                'يتثبت فوق التطبيق. تقدمك بيفضل محفوظ.',
          ),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(c),
            child: BidiText(c.tr('Later', 'بعدين')),
          ),
          FilledButton.icon(
            key: const Key('install-update'),
            onPressed: () {
              Navigator.pop(c);
              installUpdate(latest);
            },
            icon: const Icon(Icons.download),
            label: BidiText(c.tr('Update', 'تحديث')),
          ),
        ],
      ),
    );
