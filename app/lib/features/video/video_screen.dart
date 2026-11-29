// Plays YouTube videos inside the app, in an embedded frame. Search links
// become the exact videos for that search (see video_picks.dart), with the
// other good matches listed under the player; nothing leaves the app.

import 'package:material_ui/material_ui.dart';

import '../../core/bidi.dart';
import '../polyglot/ui.dart' show TrX;
import 'embed_frame.dart';
import 'video_picks.dart';

/// Channels whose page we can play as their uploads playlist, when
/// videos.json doesn't list them.
const _channelUploads = {'@CyberGerman': 'UUfa9eEAxgERe-FvnKnKfxEQ'};

bool isYoutube(Uri url) {
  final host = url.host.replaceFirst('www.', '').replaceFirst('m.', '');
  return host == 'youtube.com' ||
      host == 'youtu.be' ||
      host == 'youtube-nocookie.com';
}

Uri _embed({String? video, String? list}) =>
    Uri.https('www.youtube-nocookie.com', '/embed/${video ?? 'videoseries'}', {
      'list': ?list,
      'rel': '0',
      'playsinline': '1',
      // Who embeds the player: without it YouTube shows error 152 or 153.
      'enablejsapi': '1',
      'origin': embedOrigin(),
      'widget_referrer': embedOrigin(),
    });

/// The embed URL for a YouTube video, playlist or channel link, or null
/// when it can't be embedded as it is (searches).
Uri? youtubeEmbedUrl(Uri url, {Map<String, String> channels = const {}}) {
  final host = url.host.replaceFirst('www.', '').replaceFirst('m.', '');
  String? list;
  String? video;
  if (host == 'youtube.com' || host == 'youtube-nocookie.com') {
    list = url.queryParameters['list'];
    video = url.queryParameters['v'];
    final seg = url.pathSegments;
    if (seg.isNotEmpty &&
        seg.first.startsWith('@') &&
        (seg.length == 1 || const {'videos', 'featured'}.contains(seg[1]))) {
      list = channels[seg.first] ?? _channelUploads[seg.first];
    }
    if (seg.length >= 2 && (seg.first == 'embed' || seg.first == 'shorts')) {
      video = seg[1] == 'videoseries' ? null : seg[1];
    }
  } else if (host == 'youtu.be' && url.pathSegments.isNotEmpty) {
    video = url.pathSegments.first;
    list = url.queryParameters['list'];
  }
  if (video == null && list == null) return null;
  return _embed(video: video, list: list);
}

/// Opens a YouTube link in the in-app player: a video, a playlist, a
/// channel, or a search (which plays the best video for it). Returns false
/// only for links that aren't YouTube, so the caller can open them another
/// way.
Future<bool> openVideo(BuildContext context, Uri url, {String? title}) async {
  if (!isYoutube(url)) return false;
  await Navigator.of(context).push(
    MaterialPageRoute<void>(
      builder: (_) => VideoScreen(source: url, title: title),
    ),
  );
  return true;
}

class VideoScreen extends StatefulWidget {
  const VideoScreen({super.key, required this.source, this.title});
  final Uri source;
  final String? title;

  @override
  State<VideoScreen> createState() => _VideoScreenState();
}

class _VideoScreenState extends State<VideoScreen> {
  late final Future<(Uri?, List<VideoPick>)> _found = _find();
  int _at = 0;
  final _failed = <int>{};

  /// The video at [_at] won't play here: move on to the next one.
  void _skip(int at, int count) {
    if (!mounted || at != _at || !_failed.add(at)) return;
    final next = [
      for (var i = 0; i < count; i++)
        if (!_failed.contains(i)) i,
    ];
    setState(() => _at = next.isEmpty ? -1 : next.first);
    if (next.isNotEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: BidiText(
            context.tr(
              'That video can\'t play in the app, so here is the next one.',
              'الفيديو ده مش متاح جوه التطبيق، فشغلتلك اللي بعده.',
            ),
          ),
        ),
      );
    }
  }

  Future<(Uri?, List<VideoPick>)> _find() async {
    final picks = await VideoPicks.load();
    final direct = youtubeEmbedUrl(widget.source, channels: picks.channels);
    if (direct != null) return (direct, const <VideoPick>[]);
    return (null, await videosFor(widget.source));
  }

  @override
  Widget build(BuildContext context) {
    final t = Theme.of(context).textTheme;
    final scheme = Theme.of(context).colorScheme;
    final wide = MediaQuery.sizeOf(context).width > 900;
    Widget boxed(Widget child) => Center(
      child: ConstrainedBox(
        constraints: const BoxConstraints(maxWidth: 960),
        child: child,
      ),
    );
    return Scaffold(
      appBar: AppBar(
        title: BidiText(widget.title ?? context.tr('Video', 'فيديو')),
      ),
      body: FutureBuilder(
        future: _found,
        builder: (context, snap) {
          if (!snap.hasData) {
            return const Center(child: CircularProgressIndicator());
          }
          final (direct, picks) = snap.data!;
          final has = _at >= 0 && _at < picks.length;
          final embed = direct ?? (has ? _embed(video: picks[_at].id) : null);
          return ListView(
            key: const Key('video-screen'),
            padding: EdgeInsets.symmetric(
              horizontal: wide ? 48 : 16,
              vertical: 16,
            ),
            children: [
              boxed(
                ClipRRect(
                  borderRadius: BorderRadius.circular(16),
                  child: AspectRatio(
                    aspectRatio: 16 / 9,
                    child: ColoredBox(
                      color: Colors.black,
                      child: embed == null
                          ? Center(
                              key: const Key('video-none'),
                              child: Padding(
                                padding: const EdgeInsets.all(24),
                                child: BidiText(
                                  context.tr(
                                    'No video found for this yet.',
                                    'لسه مفيش فيديو للموضوع ده.',
                                  ),
                                  textAlign: TextAlign.center,
                                  style: t.titleMedium?.copyWith(
                                    color: Colors.white,
                                  ),
                                ),
                              ),
                            )
                          : EmbedFrame(
                              key: ValueKey(embed),
                              src: embed,
                              onError: direct != null
                                  ? null
                                  : (_) => _skip(_at, picks.length),
                            ),
                    ),
                  ),
                ),
              ),
              const SizedBox(height: 16),
              if (has) ...[
                boxed(
                  BidiText(
                    picks[_at].title,
                    key: const Key('video-title'),
                    style: t.titleMedium?.copyWith(fontWeight: FontWeight.w700),
                  ),
                ),
                if (picks[_at].channel.isNotEmpty)
                  boxed(
                    BidiText(
                      picks[_at].channel,
                      style: t.bodyMedium?.copyWith(color: scheme.outline),
                    ),
                  ),
                if (picks.length > 1) ...[
                  const SizedBox(height: 20),
                  boxed(
                    BidiText(
                      context.tr('More videos on this', 'فيديوهات تانية عن ده'),
                      style: t.titleSmall?.copyWith(
                        fontWeight: FontWeight.w700,
                      ),
                    ),
                  ),
                  const SizedBox(height: 8),
                  for (var i = 0; i < picks.length; i++)
                    if (i != _at && !_failed.contains(i))
                      boxed(
                        _PickTile(
                          key: Key('video-pick-$i'),
                          pick: picks[i],
                          onTap: () => setState(() => _at = i),
                        ),
                      ),
                ],
              ],
              if (direct?.queryParameters['list'] != null)
                boxed(
                  BidiText(
                    context.tr(
                      'This is a playlist: use the list button in the player to pick another video.',
                      'دي قائمة فيديوهات: استخدم زرار القائمة اللي في المشغل عشان تختار فيديو تاني.',
                    ),
                    style: t.bodyMedium?.copyWith(color: scheme.outline),
                  ),
                ),
            ],
          );
        },
      ),
    );
  }
}

class _PickTile extends StatelessWidget {
  const _PickTile({super.key, required this.pick, required this.onTap});
  final VideoPick pick;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final t = Theme.of(context).textTheme;
    final scheme = Theme.of(context).colorScheme;
    return InkWell(
      onTap: onTap,
      borderRadius: BorderRadius.circular(12),
      child: Padding(
        padding: const EdgeInsets.symmetric(vertical: 6),
        child: Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            ClipRRect(
              borderRadius: BorderRadius.circular(8),
              child: SizedBox(
                width: 120,
                height: 68,
                child: Stack(
                  fit: StackFit.expand,
                  children: [
                    Image.network(
                      'https://i.ytimg.com/vi/${pick.id}/mqdefault.jpg',
                      fit: BoxFit.cover,
                      errorBuilder: (_, _, _) =>
                          ColoredBox(color: scheme.surfaceContainerHighest),
                    ),
                    const Center(
                      child: Icon(
                        Icons.play_circle_fill,
                        color: Colors.white,
                        size: 30,
                      ),
                    ),
                  ],
                ),
              ),
            ),
            const SizedBox(width: 12),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  BidiText(
                    pick.title,
                    maxLines: 2,
                    overflow: TextOverflow.ellipsis,
                    style: t.bodyMedium?.copyWith(fontWeight: FontWeight.w600),
                  ),
                  if (pick.channel.isNotEmpty)
                    BidiText(
                      pick.channel,
                      style: t.bodySmall?.copyWith(color: scheme.outline),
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
