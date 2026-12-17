"""Static reader embedded asset preflight; not a rights or visual audit."""
from pathlib import Path
from bs4 import BeautifulSoup
import re, xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
book=BeautifulSoup((root/'reader.html').read_text(),'html.parser')
imgs=book.select('img')
embedded=[x for x in imgs if x.get('src','').startswith('data:image/svg+xml;base64,')]
empty=[x for x in imgs if not x.get('src')]
assert len(imgs)==447 and len(embedded)==446 and len(empty)==1
assert not book.select('iframe,object,embed,video,audio,source,script[src],link[href]')
svgs=list((root/'assets').glob('*.svg'))
for f in svgs:
    for elem in ET.parse(f).iter():
        for key,value in elem.attrib.items():
            if key.split('}')[-1] in {'href','src'}: assert value.startswith('#'), f.name
    assert not re.search(r'url\(\s*[\"\']?(?:https?:|//|file:)',f.read_text(),re.I), f.name
for style in book.select('style'):
    assert not re.search(r'url\(\s*[\"\']?(?:https?:|//|file:)|@import',style.get_text(),re.I)
print(f'PASS: {len(embedded)} embedded SVG images, {len(empty)} empty zoom placeholder; {len(svgs)} source SVGs checked for external href/src and explicit remote CSS URLs; no external script/link/media elements. Rights, provenance, visual layout and actual browser networking not verified.')
