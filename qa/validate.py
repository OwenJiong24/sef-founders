import csv,re,xml.etree.ElementTree as ET,sys
from pathlib import Path
p=Path(__file__).resolve().parents[1]
def rows(n):
 with (p/'registry'/n).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
ch=rows('chapters.tsv'); co=rows('concepts.tsv'); src=rows('sources.tsv'); cases=rows('cases.tsv'); claims=rows('claims.tsv')
for data in (ch,co,src,cases,claims):assert len({r['id'] for r in data})==len(data)
ids={r['id'] for r in ch};sids={r['id'] for r in src};assert len(ids)==75
for r in ch:
 for pre in filter(None,r['prereq'].split(',')):assert pre in ids and pre<r['id'],(r['id'],pre)
for r in co:assert r['owner_chapter'] in ids
for r in cases+claims:assert set(r['sources'].split(','))<=sids
for r in claims:assert r['case_id'] in {c['id'] for c in cases}
for f in (p/'assets').glob('*.svg'):ET.parse(f)
qs=0; figs=set();totalzh=0;totalen=0
for f in sorted((p/'chapters'/'zh').glob('*.md')):
 a=f.read_text();b=(p/'chapters'/'en'/f.name).read_text()
 for regex in [r'^## (S\d+) ·',r'<summary>(Q\d+-\d+)',r'assets/(F\d+-\d+)\.(?:zh|en)\.svg']:
  assert re.findall(regex,a,re.M)==re.findall(regex,b,re.M),(f.name,regex)
 for t in (a,b):
  assert set(re.findall(r'\[(SRC-\d{3})\]',t))<=sids
  for asset in re.findall(r'assets/([^\)]+\.svg)',t):assert (p/'assets'/asset).exists()
 qs+=len(re.findall(r'<summary>Q\d+-\d+',a));figs.update(re.findall(r'assets/(F\d+-\d+)\.',a))
 totalzh+=len(re.findall(r'[\u4e00-\u9fff]',a));totalen+=len(re.findall(r'\b[A-Za-z]+(?:[-\'][A-Za-z]+)*\b',b))
print('PASS: registry unique IDs, earlier chapter prerequisites, cross-references, SVG XML, bilingual section/question/figure parity')
print(f'{len(ch)} chapters, {len(co)} concept index records, {len(src)} sources, {len(cases)} case rows, {len(claims)} claims, {qs} question IDs, {len(figs)} semantic figures, {totalzh} Chinese Han characters, {totalen} English word tokens')
