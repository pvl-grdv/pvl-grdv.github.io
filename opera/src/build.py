from pathlib import Path
import re

src = Path(__file__).resolve().parent
letters="აბგდევზთიკლმნოპჟრსტუფქღყშჩცძწჭხჯჰ"
sounds="а б г д э в з т и к’ л м н о п’ ж р с т’ у п к гъ къ ш ч ц дз ц’ ч’ х дж һ".split()
assert len(letters)==len(sounds)
table=str.maketrans(dict(zip(letters,sounds)))
lines=(src / 'text.txt').read_text(encoding='utf-8').splitlines()
scenes=[]
for line in lines:
 if line=='=1':
  scenes[-1][2].extend([re.sub('^2[78]',str(n),v) for n,v in zip([34,35,36,37],scenes[1][2][1:])])
 elif line.startswith('#'):
  p,t=line[1:].split(' ',1)
  scenes.append((p,t,[]))
 else:scenes[-1][2].append(line)
assert len(scenes)==29
menu=body=''
num=['0']+[str(i) for i in range(1,13)]+['12а']+[str(i) for i in range(13,28)]
for n,(p,t,verses) in zip(num,scenes):
 if n in ['0','5','8','14','16']:
  act={'0':'I · Картина 1','5':'I · Картина 2','8':'II','14':'III','16':'IV'}[n]
  if menu:menu+='</optgroup>'
  menu+=f'<optgroup label="Действие {act}">'
 title=('№ '+n+' · ' if n!='0' else '')+t
 menu+=f'<option value="s{n}">{title}</option>\n'
 body+=f'<section id="s{n}"><small>Действие {act}　 /　 PDF {p}</small><h2>{title}</h2>\n'
 for v in verses:
  pg,rest=v.lstrip('-').split(' ',1)
  if v.startswith('-'):body+=f'<aside>{rest}</aside>\n';continue
  role,ka,ru=rest.split('|')
  role={'Э':'Этери','М':'Мурман','Н':'Натела','А':'Абесалом'}.get(role,role)
  phon=ka.translate(table)
  assert not re.search('[ა-ჰ]',phon) and not re.search('[а-яА-Я]',ka)
  body+=f'<article><b>{role}</b><sup>{pg}</sup><p lang="ka">{ka}</p><p class="phon">{phon}</p><p>{ru}</p></article>\n'
 body+='</section>\n'
template = (src / 'template.html').read_text(encoding='utf-8')
html = template.replace('MENU', menu + '</optgroup>').replace('BODY', body)
(src.parent / 'index.html').write_text(html, encoding='utf-8')
