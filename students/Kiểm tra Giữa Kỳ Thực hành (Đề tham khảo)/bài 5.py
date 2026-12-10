n,m=map(int,input().split())
a=list(map(int,input().split()))
for i in range(n-m+1):
  print(min(a[i:i+m]),end=" ")
