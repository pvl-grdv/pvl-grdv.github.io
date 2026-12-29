from PIL import Image,ImageDraw
import sys,ast
out=[]
def emit():
 if not out:return
 o=Image.new('L',(1260,sum(i.height for i in out)),255)
 y=0
 for i in out:o.paste(i,(0,y));y+=i.height
 o.save('tmp/pdfs/s%d.jpg'%idx[0],quality=90);idx[0]+=1;out.clear()
idx=[0]
for arg in sys.argv[1:]:
 n,*opts=arg.split(':')
 im=Image.open('tmp/pdfs/'+n+'.jpg')
 ys=[v for v in ast.literal_eval(open('tmp/pdfs/'+n+'.txt').read()) if 75<v<1930]
 ys=[v for j,v in enumerate(ys) if not j or v-ys[j-1]>90]
 if opts and opts[0]=='h':ranges=[(40,ys[0]-55)]
 elif opts and opts[0]=='f':ranges=[(0,im.height)]
 else:
  seq=opts[0] if opts else {9:'036',8:'0145',10:'01256',11:'0123567',12:'014589',7:'01234',6:'03',5:'012',4:'01',3:'0'}.get(len(ys),'0123456789')
  ranges=[(ys[j]+6,min(ys[j]+(95),ys[j+1]-39 if j+1<len(ys) else 1960)) for j in map(int,seq) if j<len(ys)]
 for a,b in ranges:
  if b<=a:continue
  i=im.crop((24,a,1416,b)).resize((1260,round((b-a)*1260/1392)))
  d=ImageDraw.Draw(i);d.line((0,0,1260,0),165);d.rectangle((0,1,23,14),fill=255);d.text((0,1),n,0)
  if sum(x.height for x in out)+i.height>1500:emit()
  out.append(i)
emit();print(idx[0])
