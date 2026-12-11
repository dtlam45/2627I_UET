a=list(input().split())
d={}
for i in a:
  if not (i in d):
    d[i]=1
  else: d[i]+=1
print(d)
