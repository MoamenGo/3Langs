import 'package:flutter/foundation.dart' show kIsWeb;
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';
import 'package:material_ui/material_ui.dart';
import 'package:supabase_flutter/supabase_flutter.dart';

import '../../core/bidi.dart';
import '../../core/providers.dart';
import '../../core/theme.dart';
import '../polyglot/ui.dart' show TrX;

/// Where password-reset and confirmation emails send people back to.
const _webAppUrl = 'https://moamengo.github.io/3Langs/';

/// Account screen: create an account or sign in with email and password
/// (Supabase Auth, free tier). An account is optional: it keeps progress
/// safe and syncs it between phone and browser.
class SignInScreen extends ConsumerStatefulWidget {
  const SignInScreen({super.key});

  @override
  ConsumerState<SignInScreen> createState() => _SignInScreenState();
}

class _SignInScreenState extends ConsumerState<SignInScreen> {
  final _email = TextEditingController();
  final _password = TextEditingController();
  bool _create = false;
  bool _showPassword = false;
  bool _busy = false;
  String? _error;
  String? _info;

  @override
  void dispose() {
    _email.dispose();
    _password.dispose();
    super.dispose();
  }

  String? _check({bool needPassword = true}) {
    final email = _email.text.trim();
    if (!RegExp(r'^[^@\s]+@[^@\s]+\.[^@\s]+$').hasMatch(email)) {
      return context.tr('Type a valid email.', 'اكتب إيميل صحيح.');
    }
    if (needPassword && _password.text.length < 6) {
      return context.tr(
        'The password needs at least 6 characters.',
        'كلمة السر لازم تكون 6 حروف أو أرقام على الأقل.',
      );
    }
    return null;
  }

  String _explain(AuthException e) {
    final code = e.code ?? '';
    final msg = e.message.toLowerCase();
    if (code == 'invalid_credentials' || msg.contains('invalid login')) {
      return context.tr(
        'Wrong email or password.',
        'الإيميل أو كلمة السر غلط.',
      );
    }
    if (code == 'user_already_exists' || msg.contains('already registered')) {
      return context.tr(
        'This email already has an account. Sign in instead.',
        'الإيميل ده عليه حساب بالفعل. سجّل دخول بدل كده.',
      );
    }
    if (code == 'email_not_confirmed' || msg.contains('not confirmed')) {
      return context.tr(
        'Confirm your email first: open the link we sent you.',
        'أكّد إيميلك الأول: افتح اللينك اللي بعتناهولك.',
      );
    }
    if (code == 'weak_password') {
      return context.tr('Pick a stronger password.', 'اختار كلمة سر أقوى.');
    }
    if (code == 'over_email_send_rate_limit' || e.statusCode == '429') {
      return context.tr(
        'Too many tries. Wait a few minutes and try again.',
        'محاولات كتير. استنى كام دقيقة وجرّب تاني.',
      );
    }
    return e.message;
  }

  Future<void> _submit() async {
    final problem = _check();
    if (problem != null) return setState(() => _error = problem);
    final client = ref.read(supabaseProvider);
    if (client == null) return;
    setState(() {
      _busy = true;
      _error = null;
      _info = null;
    });
    final email = _email.text.trim();
    try {
      if (_create) {
        final res = await client.auth.signUp(
          email: email,
          password: _password.text,
          emailRedirectTo: kIsWeb ? _webAppUrl : null,
        );
        if (res.session == null) {
          setState(
            () => _info = context.tr(
              'Almost done: open the link we sent to $email, then sign in.',
              'فاضل خطوة: افتح اللينك اللي اتبعت على $email وبعدها سجّل دخول.',
            ),
          );
          return;
        }
      } else {
        await client.auth.signInWithPassword(
          email: email,
          password: _password.text,
        );
      }
      if (!mounted) return;
      final messenger = ScaffoldMessenger.of(context);
      final done = context.tr(
        'Signed in. Your progress is saved to your account.',
        'تم تسجيل الدخول. تقدمك بيتحفظ على حسابك.',
      );
      if (context.canPop()) {
        context.pop();
      } else {
        context.go('/');
      }
      messenger.showSnackBar(SnackBar(content: BidiText(done)));
    } on AuthException catch (e) {
      setState(() => _error = _explain(e));
    } catch (e) {
      setState(
        () => _error = context.tr(
          'No connection. Check the internet and try again.',
          'مفيش اتصال. اتأكد من النت وجرّب تاني.',
        ),
      );
    } finally {
      if (mounted) setState(() => _busy = false);
    }
  }

  Future<void> _forgot() async {
    final problem = _check(needPassword: false);
    if (problem != null) return setState(() => _error = problem);
    final client = ref.read(supabaseProvider);
    if (client == null) return;
    setState(() {
      _busy = true;
      _error = null;
      _info = null;
    });
    try {
      await client.auth.resetPasswordForEmail(
        _email.text.trim(),
        redirectTo: _webAppUrl,
      );
      setState(
        () => _info = context.tr(
          'If this email has an account, a reset link is on its way.',
          'لو الإيميل ده عليه حساب، هيوصله لينك تغيير كلمة السر.',
        ),
      );
    } on AuthException catch (e) {
      setState(() => _error = _explain(e));
    } catch (_) {
      setState(
        () => _error = context.tr(
          'No connection. Check the internet and try again.',
          'مفيش اتصال. اتأكد من النت وجرّب تاني.',
        ),
      );
    } finally {
      if (mounted) setState(() => _busy = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final mx = context.mx;
    return Scaffold(
      appBar: AppBar(title: BidiText(context.tr('Account', 'الحساب'))),
      body: Center(
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 440),
          child: ListView(
            shrinkWrap: true,
            padding: const EdgeInsets.all(20),
            children: [
              Icon(Icons.account_circle_outlined, size: 56, color: mx.primary),
              const SizedBox(height: 8),
              BidiText(
                _create
                    ? context.tr('Create your account', 'اعمل حسابك')
                    : context.tr('Welcome back', 'أهلاً بيك تاني'),
                textAlign: TextAlign.center,
                style: Theme.of(context).textTheme.headlineSmall,
              ),
              const SizedBox(height: 6),
              BidiText(
                context.tr(
                  'Optional. An account keeps your progress safe and syncs it '
                      'between your phone and the browser. Without one, everything '
                      'stays on this device.',
                  'اختياري. الحساب بيحفظ تقدمك وبيزامنه بين الموبايل والمتصفح. '
                      'من غيره كل حاجة بتفضل على الجهاز ده بس.',
                ),
                textAlign: TextAlign.center,
                style: TextStyle(color: scheme.onSurfaceVariant),
              ),
              const SizedBox(height: 20),
              SegmentedButton<bool>(
                key: const Key('auth-mode'),
                segments: [
                  ButtonSegment(
                    value: false,
                    label: BidiText(context.tr('Sign in', 'تسجيل دخول')),
                  ),
                  ButtonSegment(
                    value: true,
                    label: BidiText(context.tr('New account', 'حساب جديد')),
                  ),
                ],
                selected: {_create},
                onSelectionChanged: _busy
                    ? null
                    : (v) => setState(() {
                        _create = v.first;
                        _error = null;
                        _info = null;
                      }),
              ),
              const SizedBox(height: 16),
              AutofillGroup(
                child: Column(
                  children: [
                    TextField(
                      key: const Key('auth-email'),
                      controller: _email,
                      keyboardType: TextInputType.emailAddress,
                      textDirection: TextDirection.ltr,
                      autofillHints: const [AutofillHints.email],
                      decoration: InputDecoration(
                        labelText: context.tr('Email', 'الإيميل'),
                        prefixIcon: const Icon(Icons.mail_outline),
                      ),
                    ),
                    const SizedBox(height: 12),
                    TextField(
                      key: const Key('auth-password'),
                      controller: _password,
                      obscureText: !_showPassword,
                      textDirection: TextDirection.ltr,
                      autofillHints: [
                        _create
                            ? AutofillHints.newPassword
                            : AutofillHints.password,
                      ],
                      onSubmitted: (_) => _busy ? null : _submit(),
                      decoration: InputDecoration(
                        labelText: context.tr('Password', 'كلمة السر'),
                        helperText: _create
                            ? context.tr(
                                'At least 6 characters',
                                '6 حروف أو أرقام على الأقل',
                              )
                            : null,
                        prefixIcon: const Icon(Icons.lock_outline),
                        suffixIcon: IconButton(
                          tooltip: _showPassword
                              ? context.tr('Hide', 'إخفاء')
                              : context.tr('Show', 'إظهار'),
                          icon: Icon(
                            _showPassword
                                ? Icons.visibility_off_outlined
                                : Icons.visibility_outlined,
                          ),
                          onPressed: () =>
                              setState(() => _showPassword = !_showPassword),
                        ),
                      ),
                    ),
                  ],
                ),
              ),
              const SizedBox(height: 20),
              FilledButton(
                key: const Key('auth-submit'),
                onPressed: _busy ? null : _submit,
                child: _busy
                    ? const SizedBox.square(
                        dimension: 20,
                        child: CircularProgressIndicator(strokeWidth: 2),
                      )
                    : BidiText(
                        _create
                            ? context.tr('Create account', 'اعمل الحساب')
                            : context.tr('Sign in', 'سجّل دخول'),
                      ),
              ),
              if (!_create)
                TextButton(
                  onPressed: _busy ? null : _forgot,
                  child: BidiText(
                    context.tr('Forgot your password?', 'نسيت كلمة السر؟'),
                  ),
                ),
              if (_error != null) ...[
                const SizedBox(height: 8),
                _Note(text: _error!, color: scheme.error),
              ],
              if (_info != null) ...[
                const SizedBox(height: 8),
                _Note(text: _info!, color: mx.primary),
              ],
            ],
          ),
        ),
      ),
    );
  }
}

class _Note extends StatelessWidget {
  const _Note({required this.text, required this.color});
  final String text;
  final Color color;

  @override
  Widget build(BuildContext context) => Container(
    padding: const EdgeInsets.all(12),
    decoration: BoxDecoration(
      color: color.withValues(alpha: 0.1),
      borderRadius: BorderRadius.circular(10),
      border: Border.all(color: color.withValues(alpha: 0.4)),
    ),
    child: BidiText(
      text,
      textAlign: TextAlign.center,
      style: TextStyle(color: color),
    ),
  );
}
