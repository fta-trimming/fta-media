import sys, http.server, threading, functools
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8765), functools.partial(Q, directory='.')); threading.Thread(target=srv.serve_forever, daemon=True).start()
JOBS = [('top','e0452b','up'),('eye','ef4f86','front'),('lip','ef4f86','down'),('neck','f39a1e','neck'),('chin','4b3ff0','down'),('mzside','f39a1e','side'),('mzside2','f39a1e','side'),('brow','4b3ff0','front')]
if len(sys.argv)>1: JOBS=[j for j in JOBS if j[0] in sys.argv[1:]]
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width':600,'height':600})
    for r,c,v in JOBS:
        pg.goto(f'http://127.0.0.1:8765/head.html?r={r}&c={c}&v={v}'); pg.wait_for_function("document.title=='done'", timeout=20000)
        pg.locator('canvas').screenshot(path=f'h_{r}.png')
    b.close()
srv.shutdown()
