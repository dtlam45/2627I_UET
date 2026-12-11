k=int(input())
d={}
for i in range(k):
  s=input().split()
  d[s[0]]=int(s[1])
value=int(input())
b={}
check=0
for ke,v in d.items():
  if v>value: 
    check=1
    b[ke]=v
if check==0:
  print("EMPTY")
else:
  for key in sorted(b):
    print(key,b[key])
