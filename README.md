# meld-camera-reactions

Game-style reaction effects around your **facecam** for a live stream, with a button panel and keyboard keys. Effects are drawn *around* the camera square and never over your face.

Effects: **WANTED** (star meter), **BUSTED**, **WASTED**, **MISSION PASSED**, **MONEY**, **OH NO**, **HYPE**.

Built for [Meld Studio](https://meldstudio.co) as a Browser layer; it should also work in other tools that can show a transparent web page (OBS Browser Source). Not affiliated with Meld Studio.

## Files

| File | What it is |
| --- | --- |
| `reactions.html` | The transparent overlay (1920×1080, or 1080×1920 with `?v=1`) |
| `reactions.py` | The button panel: a tiny local web server on `127.0.0.1:8778` |
| `reactions.command` | Double-click launcher for the panel (macOS) |
| `reactions-auto.js` | Optional automatic reactions (see below) |

## Set up

1. In Meld, add a **Browser** layer on top of your scene. Point it at `reactions.html` (a `file://` address, or serve the folder yourself).
2. Tell the overlay where your camera is, in canvas pixels, with `?x=&y=&s=` (left, top, side of the square), e.g. `reactions.html?x=1569&y=20&s=351`. Use `?v=1` for a vertical canvas.
3. Start the panel: double-click `reactions.command`, or run `python3 reactions.py`. Press a button, or keys **1 to 7**, and the effect plays on the overlay.
4. Preview an effect without the panel: `reactions.html?demo=wanted` (add `&loop=1` to repeat).

To press buttons from a phone on the same Wi-Fi: `python3 reactions.py --lan`. It prints an address with a one-run key; without the key, other devices are refused.

## Automatic reactions (optional)

`reactions-auto.js` plays effects by itself: a new **Kick** follower gives HYPE, a paid sub gives MONEY, a rising **YouTube subscriber** count gives MISSION PASSED (it reads `subs-data.js`, which you provide; skip it if you do not have one), and viewers can type `!wanted`, `!busted`, `!wasted`, `!passed`, `!money`, `!omg`, `!hype` in chat (20 s cooldown, so chat cannot spam the screen). It uses Meld's firehose events. Add `?auto=0` to the page address to turn it off.

## Safety notes

* The panel only answers requests from this computer (it checks the `Host` header and the `Origin`), so other web pages cannot trigger it.
* In `--lan` mode only requests with the printed key are accepted.

MIT licence.
