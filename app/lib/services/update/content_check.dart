// Makes sure a downloaded content file can be read by this build before it
// replaces the bundled copy.

import '../../data/models/content.dart';
import '../../data/models/contrast.dart';
import '../../features/video/video_picks.dart';

/// Throws when [json] is not a usable [path] (`de/a1.json`, `contrast.json`,
/// `course_outline.json`, `videos.json`).
void checkContentFile(String path, Object? json) {
  final map = json as Map<String, dynamic>;
  switch (path) {
    case 'course_outline.json':
      for (final l in map['levels'] as List) {
        OutlineLevel.fromJson(l as Map<String, dynamic>);
      }
    case 'contrast.json':
      for (final e in map['entries'] as List) {
        ContrastEntry.fromJson(e as Map<String, dynamic>);
      }
    case 'videos.json':
      VideoPicks.fromJson(map);
    default:
      // A language pack: every lesson, word and sentence must read.
      LevelContent.fromJson(map);
  }
}
