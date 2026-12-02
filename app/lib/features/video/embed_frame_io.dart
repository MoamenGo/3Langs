import 'dart:convert';

import 'package:material_ui/material_ui.dart';
import 'package:webview_flutter/webview_flutter.dart';

/// The page the player says it is embedded in. YouTube refuses to play
/// when it is missing (error 153) or claims to be youtube.com itself
/// (error 152), so it is the app's own id, as an https origin.
String embedOrigin() => 'https://com.threelang.three_lang';

/// Plays [src] (a YouTube embed URL) in a WebView, and calls [onError]
/// with YouTube's error code when the video won't play.
class EmbedFrame extends StatefulWidget {
  const EmbedFrame({super.key, required this.src, this.onError});
  final Uri src;
  final ValueChanged<int>? onError;

  @override
  State<EmbedFrame> createState() => _EmbedFrameState();
}

class _EmbedFrameState extends State<EmbedFrame> {
  late final WebViewController _c = WebViewController()
    ..setJavaScriptMode(JavaScriptMode.unrestricted)
    ..setBackgroundColor(const Color(0xFF000000))
    ..addJavaScriptChannel(
      'Player',
      onMessageReceived: (m) {
        final code = int.tryParse(m.message);
        if (code != null) widget.onError?.call(code);
      },
    );

  @override
  void initState() {
    super.initState();
    _load();
  }

  void _load() =>
      _c.loadHtmlString(_page(widget.src), baseUrl: '${embedOrigin()}/');

  @override
  void didUpdateWidget(EmbedFrame old) {
    super.didUpdateWidget(old);
    if (old.src != widget.src) _load();
  }

  static String _page(Uri src) =>
      '''<!DOCTYPE html><html><head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="strict-origin-when-cross-origin">
<style>html,body{margin:0;height:100%;background:#000}
iframe{border:0;width:100%;height:100%}</style></head><body>
<iframe id="p" src="${const HtmlEscape().convert(src.toString())}"
 allow="autoplay; encrypted-media; picture-in-picture; fullscreen"
 allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe>
<script>$playerErrorScript
watchPlayer(document.getElementById('p'), function (code) {
  Player.postMessage(String(code));
});
</script>
</body></html>''';

  @override
  Widget build(BuildContext context) => WebViewWidget(controller: _c);
}

/// Asks the YouTube iframe to report its errors (postMessage API, needs
/// enablejsapi=1) and calls back with the code.
const playerErrorScript = r'''
function watchPlayer(f, cb) {
  function hello() {
    try {
      f.contentWindow.postMessage(JSON.stringify({event: 'listening', id: 1}), '*');
      f.contentWindow.postMessage(JSON.stringify({event: 'command', func: 'addEventListener', args: ['onError'], id: 1}), '*');
    } catch (e) {}
  }
  f.addEventListener('load', function () { hello(); setTimeout(hello, 800); setTimeout(hello, 2500); });
  window.addEventListener('message', function (e) {
    if (!/youtube(-nocookie)?\.com$/.test(new URL(e.origin).hostname)) return;
    var d; try { d = typeof e.data === 'string' ? JSON.parse(e.data) : e.data; } catch (x) { return; }
    if (!d) return;
    if (d.event === 'onError') cb(d.info);
    if (d.event === 'infoDelivery' && d.info && d.info.playerState === undefined && d.info.errorCode) cb(d.info.errorCode);
  });
}
''';
