a=list(input().split())
k=int(input())
d={}
for i in range(0,len(a),2):
  if int(a[i+1])>k:
    d[a[i]]=int(a[i+1])
print(d)
