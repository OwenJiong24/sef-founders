"""Real loopback HTTP origin + persistent Chromium profile; no external network."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(root)))
Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/reader.html'
try:
 with TemporaryDirectory() as profile, sync_playwright() as pw:
  def launch(): return pw.chromium.launch_persistent_context(profile,executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'],timeout=15000,viewport={'width':390,'height':844})
  ctx=launch()
  try:
   p=ctx.pages[0]; p.goto(url,wait_until='domcontentloaded',timeout=20000)
   assert p.evaluate('location.origin')==url.rsplit('/',1)[0]
   p.locator('[data-mode=en]').click(); p.locator('#C61 .done').dispatch_event('click')
   assert p.locator('#C61 .done').get_attribute('aria-pressed')=='true'
   assert p.evaluate("localStorage.getItem('sef-mode')")=='en'
   p.reload(wait_until='domcontentloaded',timeout=20000)
   assert p.locator('body').get_attribute('class')=='mode-en'
   assert p.locator('#C61 .done').get_attribute('aria-pressed')=='true'
   print('PASS real HTTP origin and reload',flush=True)
  finally: ctx.close()
  ctx=launch()
  try:
   p=ctx.pages[0]; p.goto(url,wait_until='domcontentloaded',timeout=20000)
   assert p.locator('body').get_attribute('class')=='mode-en'
   assert p.locator('#C61 .done').get_attribute('aria-pressed')=='true'
   assert p.locator('.progress').inner_text().startswith('1 / 75')
   p.locator('#C61 .done').dispatch_event('click');p.locator('[data-mode=zh]').click()
   p.reload(wait_until='domcontentloaded',timeout=20000)
   assert p.locator('#C61 .done').get_attribute('aria-pressed')=='false'
   assert p.locator('body').get_attribute('class')=='mode-zh'
   print('PASS browser process restart, same profile/origin; clear read state persists',flush=True)
  finally:ctx.close()
finally:server.shutdown();server.server_close()
