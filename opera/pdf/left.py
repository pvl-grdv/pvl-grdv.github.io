from PIL import Image,ImageDraw
import sys
for j in range(1,len(sys.argv),10):
 o=Image.new('L',(1400,1220),255)
 for k,n in enumerate(sys.argv[j:j+10]):
  im=Image.open('tmp/pdfs/'+n+'.jpg').crop((0,0,230,2000)).resize((140,1200))
  o.paste(im,(140*k,20));ImageDraw.Draw(o).text((140*k,0),n,0)
 o.save(f'tmp/pdfs/l{j}.jpg',quality=91)
