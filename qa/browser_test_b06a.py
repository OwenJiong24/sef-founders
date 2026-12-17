from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'],timeout=10000)
    page=browser.new_page(viewport={'width':1440,'height':1000})
    page.set_default_timeout(5000)
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content((p/'reader.html').read_text(),wait_until='domcontentloaded',timeout=12000)
    # Programmatic DOM event dispatch avoids expensive whole-document scrolling.
    result=page.evaluate('''async()=>{
    const q=s=>document.querySelector(s), mode=m=>q(`[data-mode=${m}]`).click();
    if(document.querySelectorAll('.chapter[data-id]').length!==75)throw Error('chapter count');
    mode('en'); if(document.body.className!=='mode-en')throw Error('en');
    const quiz=q('#C29 .en details');quiz.querySelector('summary').click();if(!quiz.open)throw Error('quiz');
    q('#C29 .en .zoomable').click();if(!q('dialog').open)throw Error('zoom');q('dialog button').click();
    q('#C29 .done').click();if(!q('.progress').textContent.includes('1 / 75'))throw Error('progress');
    mode('both');if(document.body.className!=='mode-both')throw Error('both');
    q('#chapter-search').value='C29';q('#chapter-search').dispatchEvent(new Event('input'));if(document.querySelectorAll('aside .chapter-link:not([hidden])').length!==1)throw Error('search');
    q('#chapter-search').value='';q('#chapter-search').dispatchEvent(new Event('input'));
    const images=[...document.querySelectorAll('#C25 .zoomable img,#C26 .zoomable img,#C27 .zoomable img,#C29 .zoomable img')];
    await Promise.all(images.map(x=>{x.loading='eager';return x.decode()}));
    mode('zh');return {chapters:75,decoded:images.length,desktopWidth:document.documentElement.scrollWidth,viewport:innerWidth};}''')
    assert result['desktopWidth']<=result['viewport'],result
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors,errors
    print('PASS targeted DOM-dispatch browser tests, desktop/mobile width, images, no script errors:',result,flush=True)
    browser.close()
