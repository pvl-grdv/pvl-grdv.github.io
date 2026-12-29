from pathlib import Path
import pypdfium2 as pdf,sys,numpy as np
from PIL import Image,ImageDraw,ImageOps
doc=pdf.PdfDocument(sys.argv[1])
Path('tmp/pdfs').mkdir(parents=True,exist_ok=True)
for n in map(int,sys.argv[2:]):
 page=doc[n-1]
 im=page.render(scale=1440/page.get_width()).to_pil().convert("L")
 im=ImageOps.autocontrast(im,cutoff=(.6,30))
 im.save(f'tmp/pdfs/{n}.jpg',quality=87)
 a=np.asarray(im)<110
 b=np.array([x.mean(axis=1) for x in np.split(a[:,120:1320],10,axis=1)])
 scores=[]
 for d in np.arange(10,16,.25):
  v=np.mean([np.roll(b,round(d*j),axis=1) for j in range(5)],axis=0)
  scores.append(sum(np.roll(v,j,axis=1) for j in [-1,0,1]))
 s=np.max(scores,axis=0)
 t=np.mean(np.maximum.reduce([np.roll(s,j,axis=1) for j in range(-13,14)]),axis=0)
 peaks=[]
 for y in np.argsort(-t):
  if t[y]<.8:break
  if all(abs(y-z)>75 for z in peaks):peaks.append(int(y))
 ys=[]
 for y in sorted(peaks):
  if y<50 or y>1930:continue
  y=int(np.median(np.argmax(s[:,y-16:y+17],axis=1)))+y-16
  ys.append(y)
 print(n,ys,flush=True)
 open(f'tmp/pdfs/{n}.txt','w').write(str(ys))
