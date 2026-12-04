def xoay_trai(a,k):
  if len(a)==0: return a
  r=k%len(a)
  if r==0: return a
  t=a[0:r]
  p=a[r:len(a)]
  return p+t
a=tuple(map(int,input().split()))
k=int(input())
print(xoay_trai(a,k))
