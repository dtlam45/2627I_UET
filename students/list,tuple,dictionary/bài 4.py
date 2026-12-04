s=input().split()
d={}
for i in s:
  ss=i.split(':')
  if d.get(ss[0])==None:
    b=[]
    b.append(ss[1])
    d[ss[0]]=b
  else:
    d[ss[0]].append(ss[1])
print(d)
    
  
