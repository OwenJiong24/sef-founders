"""Offline actual Chromium DOM/layout test. No URL navigation or persistence claim."""
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'],timeout=12000)
 try:
  p=b.new_page(viewport={'width':1440,'height':900}); p.set_default_timeout(8000); errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_content((root/'reader.html').read_text(),wait_until='domcontentloaded',timeout=25000)
  assert p.locator('article[data-id]').count()==75
  for width,height in [(1440,900),(390,844)]:
   p.set_viewport_size({'width':width,'height':height})
   for mode in ['zh','en','both']:
    p.locator(f'[data-mode={mode}]').click();assert p.locator('body').get_attribute('class')=='mode-'+mode
    dims=p.evaluate('''() => ({w:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth})''');assert dims['scroll']<=dims['w']+1,(mode,width,dims)
    print('PASS viewport',width,height,mode,dims,flush=True)
  p.locator('#chapter-search').fill('C75');assert p.locator('.chapter-link:visible').count()==1
  p.locator('#chapter-search').fill('');assert p.locator('.chapter-link:visible').count()==84
  p.locator('#C75 .done').dispatch_event('click');assert p.locator('#C75 .done').get_attribute('class')=='done read';p.locator('#C75 .done').dispatch_event('click')
  p.locator('#C75 details summary').first.dispatch_event('click');assert p.locator('#C75 details').first.get_attribute('open') is not None
  p.locator('#C75 .zoomable').first.dispatch_event('click');assert p.locator('dialog').get_attribute('open') is not None;p.locator('dialog button').click()
  assert p.locator('#cap-A').count()==1 and p.locator('#cap-B').count()==1
  assert p.locator('#cap-grading details').get_attribute('open') is None
  p.locator('#cap-grading summary').dispatch_event('click');assert p.locator('#cap-grading details').get_attribute('open') is not None
  assert p.locator('#C75 .done').get_attribute('aria-pressed')=='false'
  assert p.locator('.progress').is_visible()
  print('PASS capstone forms, collapsed grading, mobile progress and accessible read toggle',flush=True)
  assert not errors,errors
  print('PASS actual Chromium offline search, mode, mark/unmark, details, zoom; origin reload/persistence not tested',flush=True)
 finally:b.close()
