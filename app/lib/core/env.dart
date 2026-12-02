// Build-time configuration. Pass values with --dart-define, for example:
//   flutter run --dart-define=SUPABASE_URL=https://xyz.supabase.co \
//               --dart-define=SUPABASE_PUBLISHABLE_KEY=sb_publishable_...
// Or put them in a file and use --dart-define-from-file=env.json (see
// env.example.json). Without Supabase values the app runs fully offline.

class Env {
  // 3Lang's own Supabase project. The publishable key is made to ship inside
  // apps (row level security protects the data), so it is the default here
  // and every build, Android and web, has accounts and usage stats.
  static const supabaseUrl = String.fromEnvironment(
    'SUPABASE_URL',
    defaultValue: 'https://gacdhhweghfevssmzkoc.supabase.co',
  );
  static const supabasePublishableKey = String.fromEnvironment(
    'SUPABASE_PUBLISHABLE_KEY',
    defaultValue: 'sb_publishable_03LlYW5vXsihRsa80pEb8A_a8OPHTj0',
  );

  /// Public LanguageTool API (free, about 20 requests a minute). Point this
  /// at a self-hosted LanguageTool server to remove the limit.
  static const languageToolUrl = String.fromEnvironment(
    'LANGUAGETOOL_URL',
    defaultValue: 'https://api.languagetool.org/v2',
  );

  /// Version name, kept in step with pubspec.yaml.
  static const appVersion = '1.4.0';

  /// CI run number (`--dart-define=BUILD_NUMBER=...`); 0 for local builds.
  static const buildNumber = int.fromEnvironment('BUILD_NUMBER');

  /// Set by main() once Supabase started; false in tests and offline starts.
  static bool supabaseReady = false;

  static bool get hasSupabase =>
      supabaseUrl.isNotEmpty && supabasePublishableKey.isNotEmpty;
}
