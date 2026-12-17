from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 page=browser.new_page(viewport={'width':1440,'height':1000},device_scale_factor=1)
 errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content((p/'reader.html').read_text(),wait_until='load')
 assert page.locator('body').get_attribute('class')=='mode-zh'
 assert page.locator('.chapter[data-id]').count()==75
 page.screenshot(path='/mnt/data/sef_v07_preview.png')
 # Verify language, zoom, answer reveal, and progress.
 page.locator('[data-mode=en]').click();assert page.locator('body').get_attribute('class')=='mode-en'
 assert page.locator('#C01 .en').first.is_visible() and not page.locator('#C01 .zh').first.is_visible()
 page.locator('#C20 .en details').first.locator('summary').click();assert page.locator('#C20 .en details').first.get_attribute('open') is not None
 page.locator('#C20 .en .zoomable').first.click();assert page.locator('dialog').is_visible();page.locator('dialog button').click();assert not page.locator('dialog').is_visible()
 page.locator('#C20 .done').click();assert '1 / 75' in page.locator('.progress').inner_text()
 page.locator('[data-mode=both]').click();assert page.locator('#C01 .en').first.is_visible() and page.locator('#C01 .zh').first.is_visible()
 page.locator('#chapter-search').fill('C69');assert page.locator('aside .chapter-link:visible').count()==1;page.locator('#chapter-search').fill('')
 assert page.locator('#app-cases').count()==1 and page.locator('#app-labs').count()==1
 # visible images decode, no overflow on desktop or mobile.
 page.evaluate("Promise.all(Array.from(document.querySelectorAll('#C18 .zoomable img, #C19 .zoomable img, #C20 .zoomable img')).map(x=>{x.loading='eager';return x.decode()}))")
 assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
 page.locator('#C20-S03').scroll_into_view_if_needed();page.screenshot(path='/mnt/data/sef_v07_bilingual.png')
 page.set_viewport_size({'width':390,'height':844});page.locator('[data-mode=zh]').click();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
 assert not errors,errors
 browser.close()
print('PASS: Chromium set_content rendering (file/localhost navigation blocked by environment), 3 language modes, quiz reveal, B04B SVG decoding and zoom, session progress (storage persistence untested), desktop/mobile width, no page errors.')
