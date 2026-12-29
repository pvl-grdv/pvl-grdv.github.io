from PIL import Image,ImageDraw,ImageOps
import sys,ast,pypdfium2
doc=pypdfium2.PdfDocument(sys.argv[1])
root='tmp/pdfs/'
out=[]
w=int(sys.argv[2])
for arg in sys.argv[3:]:
 n,seq=arg.split(':')
 pg=doc[int(n)-1]
 im=pg.render(scale=2880/pg.get_width()).to_pil().convert('L')
 ys=[v for v in ast.literal_eval(open(root+n+'.txt').read()) if 75<v<1930]
 ys=[v for j,v in enumerate(ys) if not j or v-ys[j-1]>90]
 for j in seq:
  y=ys[int(j,16)]*2
  i=ImageOps.autocontrast(im.crop((105,y-16,2800,y+260)),cutoff=(1,20)).resize((w,round(w*276/2695)))
  d=ImageDraw.Draw(i);d.rectangle((0,0,25,14),fill=255);d.text((0,0),n+j,0)
  out.append(i)
k=max(1,1500//i.height)
for idx in range(0,len(out),k):
 part=out[idx:idx+k]
 o=Image.new('L',(w,len(part)*i.height),255)
 for j,i in enumerate(part):o.paste(i,(0,j*i.height))
 o.save(root+'check%d.png'%(idx//k))
print(1+idx//k)
