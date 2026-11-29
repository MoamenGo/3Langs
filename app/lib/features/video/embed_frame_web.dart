import 'dart:convert';
import 'dart:js_interop';

import 'package:material_ui/material_ui.dart';
import 'package:web/web.dart' as web;

/// The page the player says it is embedded in: this site.
String embedOrigin() => web.window.location.origin;

/// Plays [src] (a YouTube embed URL) in an iframe inside the page, and
/// calls [onError] with YouTube's error code when the video won't play.
class EmbedFrame extends StatefulWidget {
  const EmbedFrame({super.key, required this.src, this.onError});
  final Uri src;
  final ValueChanged<int>? onError;

  @override
  State<EmbedFrame> createState() => _EmbedFrameState();
}

class _EmbedFrameState extends State<EmbedFrame> {
  web.HTMLIFrameElement? _f;
  late final JSFunction _listener = ((web.MessageEvent e) {
    final f = _f;
    if (f == null || e.source != f.contentWindow) return;
    final data = e.data;
    if (!data.isA<JSString>()) return;
    try {
      final d = jsonDecode((data as JSString).toDart);
      if (d is Map && d['event'] == 'onError') {
        final code = d['info'];
        if (code is num) widget.onError?.call(code.toInt());
      }
    } catch (_) {}
  }).toJS;

  @override
  void initState() {
    super.initState();
    web.window.addEventListener('message', _listener);
  }

  @override
  void dispose() {
    web.window.removeEventListener('message', _listener);
    super.dispose();
  }

  void _hello() {
    final w = _f?.contentWindow;
    if (w == null) return;
    for (final m in [
      {'event': 'listening', 'id': 1},
      {
        'event': 'command',
        'func': 'addEventListener',
        'args': ['onError'],
        'id': 1,
      },
    ]) {
      w.postMessage(jsonEncode(m).toJS, '*'.toJS);
    }
  }

  @override
  Widget build(BuildContext context) => HtmlElementView.fromTagName(
    key: ValueKey(widget.src),
    tagName: 'iframe',
    onElementCreated: (Object e) {
      final f = _f = e as web.HTMLIFrameElement;
      f.src = widget.src.toString();
      f.style.border = 'none';
      f.style.width = '100%';
      f.style.height = '100%';
      f.allow =
          'accelerometer; autoplay; encrypted-media; gyroscope; '
          'picture-in-picture; fullscreen';
      f.allowFullscreen = true;
      f.referrerPolicy = 'strict-origin-when-cross-origin';
      f.addEventListener(
        'load',
        ((web.Event _) {
          _hello();
          Future.delayed(const Duration(milliseconds: 800), _hello);
          Future.delayed(const Duration(milliseconds: 2500), _hello);
        }).toJS,
      );
    },
  );
}
