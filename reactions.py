#!/usr/bin/env python3
"""Button panel for the camera reaction overlay (reactions.html).

  python3 reactions.py          panel at http://127.0.0.1:8778 (this Mac only)
  python3 reactions.py --lan    also reachable from a phone on the same Wi-Fi
                                (the address, with a one-run key, is printed)

Press a button (or keys 1-7) and the overlay in Meld plays that effect."""
import json, secrets, socket, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

PORT = 8778
LAN = '--lan' in sys.argv
KEY = secrets.token_urlsafe(6) if LAN else ''
BUTTONS = [('wanted', '★ WANTED', '#b8202c'), ('busted', '🚔 BUSTED', '#1f4fbf'), ('wasted', '💀 WASTED', '#6d0b16'),
           ('passed', '🏆 MISSION PASSED', '#9a7a00'), ('money', '💵 MONEY', '#147a3c'), ('omg', '😱 OH NO', '#8a1f78'),
           ('hype', '🔥 HYPE', '#b25400')]
state = {'n': 0, 'fx': ''}

PAGE = """<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Camera reactions</title>
<style>body{margin:0;background:#111;color:#fff;font:600 18px -apple-system,sans-serif;padding:16px}
h1{font-size:18px;margin:0 0 12px}div{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(150px,1fr))}
button{border:0;border-radius:14px;color:#fff;font:700 20px -apple-system,sans-serif;padding:28px 8px}
button:active{transform:scale(.96)}small{display:block;opacity:.7;font-size:13px;margin-top:6px}p{opacity:.6;font-size:14px}</style>
<h1>Camera reactions</h1><div>__BUTTONS__</div><p id="m">Click a button or press keys 1-7.</p>
<script>const K=new URLSearchParams(location.search).get('k')||'';const N=__NAMES__;
async function go(f){const r=await fetch('/trigger?fx='+f+'&k='+K,{method:'POST'});document.getElementById('m').textContent=r.ok?'Played: '+f:'Failed';}
addEventListener('keydown',e=>{const f=N[+e.key-1];if(f&&!e.repeat)go(f);});</script>"""


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send(self, code, body, ctype='application/json', cors=False):
        data = body.encode()
        self.send_response(code)
        self.send_header('Content-Type', ctype + '; charset=utf-8')
        self.send_header('Content-Length', str(len(data)))
        self.send_header('Cache-Control', 'no-store')
        if cors:                       # the overlay is a file:// page
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Private-Network', 'true')
        self.end_headers()
        self.wfile.write(data)

    def local(self):
        return self.client_address[0] == '127.0.0.1'

    def allowed(self, q):
        # Host check blocks other websites from reaching the panel through DNS tricks.
        host = (self.headers.get('Host') or '').split(':')[0]
        if self.local():
            return host in ('127.0.0.1', 'localhost')
        return LAN and q.get('k', [''])[0] == KEY

    def do_GET(self):
        u = urlparse(self.path); q = parse_qs(u.query)
        if u.path == '/state':
            return self.send(200, json.dumps(state), cors=True)
        if u.path == '/' and self.allowed(q):
            b = ''.join(f'<button style="background:{c}" onclick="go(\'{k}\')">{t}<small>{i}</small></button>'
                        for i, (k, t, c) in enumerate(BUTTONS, 1))
            page = PAGE.replace('__BUTTONS__', b).replace('__NAMES__', json.dumps([k for k, _, _ in BUTTONS]))
            return self.send(200, page, 'text/html')
        self.send(404, '{}')

    def do_POST(self):
        u = urlparse(self.path); q = parse_qs(u.query)
        fx = q.get('fx', [''])[0]
        origin = self.headers.get('Origin')
        same_origin = origin is None or origin == f"http://{self.headers.get('Host')}"
        if u.path == '/trigger' and self.allowed(q) and same_origin and fx in [k for k, _, _ in BUTTONS]:
            state['n'] += 1; state['fx'] = fx
            return self.send(200, json.dumps(state))
        self.send(403, '{}')


if __name__ == '__main__':
    srv = ThreadingHTTPServer(('0.0.0.0' if LAN else '127.0.0.1', PORT), H)
    print(f'Mac:   http://127.0.0.1:{PORT}', flush=True)
    if LAN:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            s.connect(('10.255.255.255', 1)); ip = s.getsockname()[0]
        finally:
            s.close()
        print(f'Phone: http://{ip}:{PORT}/?k={KEY}', flush=True)
    srv.serve_forever()
