a=list(map(int,input().split()))
b=list(map(int,input().split()))
c=[]
for i in a:
  if (i in b) and not (i in c):
    c.append(i)
print(c)
