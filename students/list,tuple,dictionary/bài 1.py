a=list(map(int,input().split()))
d={}
for i in a:
  d[i]=d.get(i,0)+1
print(list(d.keys()))
