# photographs the rooms of the browser game flat, so a Game Boy Advance can hold them up
import json,re
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE=Path(__file__).parent;ROOT=HERE.parents[2]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page()
    g.route('**/*',lambda r:r.fulfill(path=str(ROOT)+re.sub(r'^https?://localhost','',r.request.url)+('index.html' if r.request.url.endswith('/') else '')))
    g.goto('http://localhost/cupboard/kevin-goes-out/');g.wait_for_timeout(1500);json.dump(g.evaluate((HERE/'bake.js').read_text()),open('/tmp/bake.json','w'));b.close()
