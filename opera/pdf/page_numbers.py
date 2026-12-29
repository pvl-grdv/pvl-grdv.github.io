import sys
from PIL import Image,ImageDraw
pages=range(*map(int,sys.argv[1:])) if len(sys.argv)>1 else range(27,380)
o=Image.new('L',(1100,((len(pages)+9)//10)*39),255)
for j,n in enumerate(pages):
 i=Image.open(f'tmp/pdfs/{n}.jpg').crop((630,8,810,106)).resize((74,39))
 x=j%10*110;y=j//10*39
 o.paste(i,(x+30,y));ImageDraw.Draw(o).text((x,y+12),str(n),0)
o.save('tmp/pdfs/num.jpg',quality=94)
