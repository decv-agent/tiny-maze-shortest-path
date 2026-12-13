import glob,re;w=open('/out'+(f:=glob.glob('/in*/*')[0])[3:-2]+'out','w')
for g in re.findall(r'[.#SE]\D*',open(f).read()):
 g+='#'*(c:=g.find('\n')+1);e=g.find('E');q=v={g.find('S')};d=0
 while q and q-{e}==q:d+=1;q,v={p+x for p in q for x in(1,-1,c,-c)if g[p+x]>'#'}-v,q
 print(d*(e in q)or-1,file=w)