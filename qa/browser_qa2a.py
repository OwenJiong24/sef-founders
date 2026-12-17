"""Full book interaction sample and persistence on a local file origin, not simulated storage."""
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'],timeout=12000)
 try:
  c=b.new_context(viewport={'width':1440,'height':1000});p=c.new_page();p.set_default_timeout(6000)
  errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  url=(root/'reader.html').as_uri()
  if '--intercepted-origin' in sys.argv:
   url='https://sef-reader.invalid/reader.html'
   c.route(url,lambda route:route.fulfill(status=200,content_type='text/html; charset=utf-8',body=(root/'reader.html').read_text()))
  p.goto(url,wait_until='domcontentloaded',timeout=15000)
  print('origin loaded:',url,flush=True)
  # Save invalid and stale state, exercise actual reload and storage across pages in context.
  p.evaluate("localStorage.setItem('sef-read','null');localStorage.setItem('sef-mode','bad')")
  p.reload(wait_until='domcontentloaded',timeout=15000)
  assert p.locator('.progress').inner_text().startswith('0 / 75')
  p.evaluate("localStorage.setItem('sef-read',JSON.stringify(['C01','C01','C99',42]));localStorage.setItem('sef-mode','en')")
  p.reload(wait_until='domcontentloaded',timeout=15000)
  assert p.locator('.progress').inner_text().startswith('1 / 75')
  assert p.locator('body').get_attribute('class')=='mode-en'
  p.locator('#C75 .done').dispatch_event('click');p.reload(wait_until='domcontentloaded',timeout=15000)
  assert p.locator('.progress').inner_text().startswith('2 / 75')
  print('PASS actual reload persistence and invalid/stale storage recovery',flush=True)
  assert not errors,errors
 finally:b.close()
