import glob;f,=glob.glob('/input/*')
a=open(f).read().split()[1:];w=open('/output/'+f[7:-2]+'out','w').write
while a:
 r,c=map(int,a[:2]);c+=1;g=a[2:2+r];a=a[2+r:]
 h='#'*c;g=h+'#'.join(g)+h
 e=g.find('E');q=v={g.find('S')};d=0
 while q and e not in q:
  d+=1;q={p+x for p in q for x in(1,-1,c,-c)if g[p+x]>'#'}-v;v|=q
 w(f'{d*(e in q)or-1}\n')