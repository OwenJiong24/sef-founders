"""Cross-format candidate integrity and targeted content checks; no independent review claim."""
import os
from pathlib import Path
from zipfile import ZipFile
from collections import Counter
from urllib.parse import unquote
import posixpath,re,csv,hashlib,json
from lxml import etree as E
from bs4 import BeautifulSoup
import fitz
p=Path(__file__).resolve().parents[1];out=p/'exports/candidate'; book=BeautifulSoup((p/'reader.html').read_text(),'html.parser')
chapters=[r['id'] for r in csv.DictReader((p/'registry/chapters.tsv').open(),delimiter='\t')]; ids=set(chapters)
assert len(chapters)==75
for lang in ['zh','en']:
    z=ZipFile(out/f"SEF_v{os.environ.get('SEF_EPUB_VERSION','0.62')}_candidate_{lang.upper()}.epub"); names=set(z.namelist()); root=E.fromstring(z.read('META-INF/container.xml')); opfpath=root.find('.//{*}rootfile').get('full-path'); opf=E.fromstring(z.read(opfpath)); base=posixpath.dirname(opfpath); manifest=list(opf.find('{*}manifest')); mi={x.get('id'):x for x in manifest}; assert len(mi)==len(manifest)
    def target(x):return posixpath.normpath(posixpath.join(base,unquote(x.get('href'))))
    targets=[target(x) for x in manifest]; assert len(set(targets))==len(targets) and set(targets)<=names
    assert names-set(targets)=={'mimetype','META-INF/container.xml'} or all(n in {'mimetype','META-INF/container.xml'} or n==opfpath or n.endswith('/') or n=='META-INF/com.apple.ibooks.display-options.xml' for n in names-set(targets)),names-set(targets)
    spine=[x.get('idref') for x in opf.find('{*}spine')];assert len(spine)==len(set(spine))==86 and all(i in mi and mi[i].get('media-type')=='application/xhtml+xml' for i in spine)
    docs=[(target(mi[i]),E.fromstring(z.read(target(mi[i])))) for i in spine];actual=[];qcount=0;alt=0
    for name,d in docs:
        assert d.get('lang')==('zh-CN' if lang=='zh' else 'en-US')
        ch=[x for x in d.xpath('//@id') if x in ids];actual+=ch
        if ch:
            cid=ch[0]; src=(p/'chapters'/lang/f'{cid}.md').read_text(); expected=re.findall(r'<summary>(Q\d{2}-\d{2})',src); observed=re.findall(r'Q\d{2}-\d{2}',' '.join(d.itertext()));assert Counter(expected)==Counter(observed),(lang,cid,expected,observed);qcount+=len(expected)
        for im in d.xpath('//*[local-name()="img"]'):assert im.get('alt','').strip();alt+=1
    assert actual==chapters and qcount==433 and alt==223
    navs=[x for x in manifest if 'nav' in x.get('properties','').split()];assert len(navs)==1; nav=E.fromstring(z.read(target(navs[0]))); tocs=nav.xpath('//*[local-name()="nav" and @*[local-name()="type"]="toc"]');assert len(tocs)==1
    entries=[(''.join(a.itertext()),a.get('href')) for a in tocs[0].xpath('./*[local-name()="ol"]/*[local-name()="li"]/*[local-name()="a"]')]; navchap=[re.match(r'C\d{2}',t).group() for t,_ in entries if re.match(r'C\d{2}\b',t)];assert navchap==chapters
    for track in ['A','B']:
        c=book.select_one(f'#cap-{track} .{lang}'); assert c and len(c.get_text(strip=True))>500
        source=(p/'qa/capstone'/f'{track}_{lang}.md').read_text(); expected=Counter(re.findall(r'\b[AB][1-5]\b',source)); assert expected==Counter(re.findall(r'\b[AB][1-5]\b',c.get_text(' ',strip=True)))
        assert any(f'cap-{track}' in d.xpath('//@id') for _,d in docs)
    assert book.select_one('#cap-grading details:not([open])')
    print(lang,'EPUB manifest',len(mi),'spine',len(spine),'chapter order',len(actual),'chapter question IDs',qcount,'nonempty image alt',alt,'top-level nav chapter order and assessment forms PASS')
# Bilingual fenced blocks: actual code identical except explicitly translated SQL comments.
blocks=0;localized=[]
for cid in chapters:
    a,b=[re.findall(r'^```([^\n]*)\n(.*?)^```', (p/'chapters'/l/f'{cid}.md').read_text(),re.M|re.S) for l in ['zh','en']];assert len(a)==len(b)
    for (la,aa),(lb,bb) in zip(a,b):
        assert la==lb;blocks+=1
        if aa!=bb:
            assert la=='sql' and re.sub(r'^--[^\n]*\n','',aa,flags=re.M)==re.sub(r'^--[^\n]*\n','',bb,flags=re.M),(cid,la)
            localized.append(cid)
print('Bilingual fenced blocks',blocks,'pairs; localized comment-only exceptions',localized)
# Verify both candidate answer books have expected chapter navigation, full exercise IDs.
for lang in ['zh','en']:
    f=out/f'SEF_v0.62_answers_{lang.upper()}.pdf'; expected=set(re.findall(r'^\*\*(Q\d{2}-\d{2})', (p/'appendices'/f'answers_{lang}.md').read_text(),re.M));assert len(expected)==433
    with fitz.open(f) as d:
        txt='\n'.join(page.get_text() for page in d); assert expected==set(re.findall(r'Q\d{2}-\d{2}',txt)); toc=d.get_toc(); chapter_toc={x[1]:x[2] for x in toc if re.fullmatch(r'C\d{2}',x[1])};assert set(chapter_toc)==ids
        links=[l for page in d for l in page.get_links() if l['kind'] in (fitz.LINK_GOTO,fitz.LINK_NAMED)];assert len(links)==75 and all(0<=l['page']<len(d) for l in links); assert {l['nameddest']:l['page']+1 for l in links}=={'answer-'+cid:page for cid,page in chapter_toc.items()}
        for page in d:
            pix=page.get_pixmap(matrix=fitz.Matrix(.5,.5),colorspace=fitz.csGRAY,alpha=False);assert min(pix.samples)<240
        print(lang,'answer PDF',len(d),'pages rasterized; 433 question IDs, 75 chapter bookmarks and target pages covered')
print('Scope: cross-format structural and fenced-block parity; not full translation or visual acceptance.')
