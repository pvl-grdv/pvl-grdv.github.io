import ast,sys
for n in range(*map(int,sys.argv[1:])):
 ys=[v for v in ast.literal_eval(open(f'tmp/pdfs/{n}.txt').read()) if 75<v<1930]
 ys=[v for j,v in enumerate(ys) if not j or v-ys[j-1]>90]
 print(n,len(ys),*[round((x-y)/10) for x,y in zip(ys, [0]+ys)])
