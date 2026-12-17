import os
from zipfile import ZipFile,ZIP_STORED
from pathlib import Path
from lxml import etree
from urllib.parse import urlsplit,unquote
from collections import Counter
import hashlib,posixpath,re,fitz
p=Path(__file__).resolve().parents[1];out=p/'exports/candidate'; chapters={f'C{i:02d}' for i in range(1,76)}
for lang in ['en','zh']:
 z=ZipFile(out/f"SEF_v{os.environ.get('SEF_EPUB_VERSION','0.62')}_candidate_{lang.upper()}.epub"); n=set(z.namelist());assert z.testzip() is None;assert z.infolist()[0].filename=='mimetype' and z.infolist()[0].compress_type==ZIP_STORED and z.read('mimetype')==b'application/epub+zip'
 for x in n:
  if x.endswith(('.xml','.opf','.ncx','.xhtml','.svg')):etree.fromstring(z.read(x))
 source={hashlib.sha256(x.read_bytes()).hexdigest() for x in (p/'assets').glob(f'*.{lang}.svg')}; output={hashlib.sha256(z.read(x)).hexdigest() for x in n if x.endswith('.svg')}; assert source==output and len(source)==223
 docs={x:etree.fromstring(z.read(x)) for x in n if x.endswith('.xhtml')}; ids={x:set(d.xpath('//@id')) for x,d in docs.items()}; assert len(docs)==86 and len(set.union(*ids.values()) & chapters)==75
 for x,d in docs.items():
  rawids=d.xpath('//@id');assert len(rawids)==len(set(rawids)),x
  for ref in d.xpath('//@href|//@src'):
   u=urlsplit(ref)
   if u.scheme or u.netloc:continue
   target=posixpath.normpath(posixpath.join(posixpath.dirname(x),unquote(u.path))) if u.path else x
   assert target in n and (not u.fragment or target not in docs or unquote(u.fragment) in ids[target]),(x,ref)
 assert sum(len(d.xpath('//*[local-name()="img"]')) for d in docs.values())==223
 bank=next(d for x,d in docs.items() if 'app-answers' in ids[x]); expected=set(re.findall(r'Q\d{2}-\d{2}',(p/'appendices'/f'answers_{lang}.md').read_text()));assert len(expected)==433
 assert expected==set(re.findall(r'Q\d{2}-\d{2}',''.join(bank.itertext())))
 doc=fitz.open(out/f'SEF_v0.62_answers_{lang.upper()}.pdf');text='\n'.join(page.get_text() for page in doc); found=set(re.findall(r'Q\d{2}-\d{2}',text)); assert expected<=found,(lang,expected-found)
 assert len(doc)>1 and all(page.get_text().strip() for page in doc); print(lang,'EPUB: 86 XHTML, 75 chapter IDs, 223 identical SVG, 433 answer IDs, XML and all local refs OK; answer PDF:',len(doc),'pages, all 433 question IDs, no empty-text page.')
print('Structural candidate checks only; no EPUBCheck or full device rendering, no full-book PDF.')
