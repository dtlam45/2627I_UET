a=list(map(int,input().split()))
d={}
q=1
m=999999999999999999
for i in a:
  if d.get(i)==None:
    d[i]=1
    if q==1:
      m=min(m,i)
  else:
    d[i]+=1
    if d[i]>q:
      q=d[i]
      m=i
    else:
      if d[i]==q:
        m=min(m,i)
print(m)
