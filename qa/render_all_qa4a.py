"""Render every project SVG using CairoSVG and make review contact sheets. Raster success is not a visual acceptance."""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import csv,io,sys
from PIL import Image,ImageDraw,ImageChops
import cairosvg
root=Path(__file__).resolve().parents[1]
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'qa'/'qa4a_render'
out.mkdir(parents=True,exist_ok=True)
def render(f):
 try:
  png=cairosvg.svg2png(url=str(f),output_width=960)
  im=Image.open(io.BytesIO(png)).convert('RGB');box=ImageChops.difference(im,Image.new('RGB',im.size,'white')).getbbox()
  if box is None:raise ValueError('blank white raster')
  thumb=im.copy();thumb.thumbnail((440,230));thumb.save(out/(f.stem+'.png'))
  return (f.name,'PASS',im.width,im.height,str(box),'')
 except Exception as e:return(f.name,'FAIL',0,0,'',str(e))
if __name__=='__main__':
 files=sorted((root/'assets').glob('*.svg'));assert len(files)==446
 with ProcessPoolExecutor(max_workers=6) as ex:rows=list(ex.map(render,files))
 with (root/'qa'/'QA4A_SVG_RENDER.tsv').open('w') as h:
  w=csv.writer(h,delimiter='\t');w.writerow(['file','status','width','height','nonwhite_bbox','error']);w.writerows(rows)
 for i in range(0,len(rows),24):
  sheet=Image.new('RGB',(1800,1560),'#e8eef0');d=ImageDraw.Draw(sheet)
  for j,row in enumerate(rows[i:i+24]):
   x=j%4*450;y=j//4*260;d.text((x+5,y+3),row[0],fill='black');f=out/(Path(row[0]).stem+'.png')
   if f.exists():
    im=Image.open(f);sheet.paste(im,(x+(450-im.width)//2,y+22))
  sheet.save(out/f'sheet_{i//24+1:02}.jpg',quality=88)
 print('rendered',sum(r[1]=='PASS' for r in rows),'/',len(rows),'contact sheets',(len(rows)+23)//24);assert all(r[1]=='PASS' for r in rows)
