from pathlib import Path
import pypdfium2 as pdf,sys
from PIL import Image,ImageDraw
doc=pdf.PdfDocument(sys.argv[1])
Path('tmp/pdfs').mkdir(parents=True,exist_ok=True)
w=int(sys.argv[2])
nums=list(map(int,sys.argv[3:]))
for k,n in enumerate(nums):
 page=doc[n-1]
 t=page.get_textpage().get_text_range()
 print(n,len(t),t[:60])
 im=page.render(scale=w/page.get_width()).to_pil().convert("L")
 im.save(f'tmp/pdfs/{n}.jpg',quality=92)
 if w<400:
  if not k: out=Image.new('L',(5*w,((len(nums)+4)//5)*(int(w*1.6))),255)
  x,y=k%5*w,k//5*int(w*1.6)
  out.paste(im,(x,y+15));ImageDraw.Draw(out).text((x,y),str(n),0)
if w<400:out.save('tmp/contact.jpg')
