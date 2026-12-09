// Automatic camera reactions, with no video analysis (so no extra load on the Mac):
//   new Kick follower -> HYPE      new YouTube subscriber -> MISSION PASSED
//   paid sub / member  -> MONEY    chat commands: !wanted !busted !wasted !passed !money !omg !hype
// The buttons in reactions.py keep working as before. ?auto=0 on the page address turns this off.
(function () {
  if (new URLSearchParams(location.search).get('auto') === '0') return;
  var COOLDOWN = 20000, GAP = 6000, lastChat = 0, lastAny = 0, subs = null;

  function fire(name) {                       // one effect at a time, never back to back
    var now = Date.now();
    if (now - lastAny < GAP) return false;
    lastAny = now; play(name); return true;
  }
  function chat(m) {
    var word = String((m && m.raw) || '').trim().toLowerCase();
    var cmd = /^!(wanted|busted|wasted|passed|money|omg|hype)$/.exec(word);
    if (!cmd || Date.now() - lastChat < COOLDOWN) return;     // viewers cannot spam the screen
    if (fire(cmd[1])) lastChat = Date.now();
  }
  function follow() { fire('hype'); }
  function paid() { fire('money'); }
  function count(v) {                          // subscriber number from subcount.py
    if (subs !== null && v > subs) fire('passed');
    subs = v;
  }
  window.AUTO_TEST = { chat: chat, follow: follow, paid: paid, count: count };

  if (window.Firehose) {
    var feed = new window.Firehose();
    feed.on('chat', chat); feed.on('follow', follow); feed.on('sub', paid);
  }
  (function poll() {
    var s = document.createElement('script');
    s.src = 'subs-data.js?t=' + Date.now();
    s.onload = function () { if (window.MG_SUBS && window.MG_SUBS.subs > 0) count(window.MG_SUBS.subs); s.remove(); };
    s.onerror = function () { s.remove(); };
    document.head.appendChild(s);
    setTimeout(poll, 10000);
  })();
})();
