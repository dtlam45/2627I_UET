a=list(map(int,input().split()))
b=[]
b.append(a[0])
for i in range(1,len(a)):
  b.append(b[i-1]+a[i])
print(b)
