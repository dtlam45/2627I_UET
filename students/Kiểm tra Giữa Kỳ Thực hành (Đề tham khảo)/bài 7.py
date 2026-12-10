def trai(l):
  i=1
  for j in range(1,l):
    i+=2
    if i%13==0: i+=2
  return i
def phai(r):
  if r==0: return 0
  i=2
  for j in range(1,r):
    i+=2
    if i%13==0: i+=2
  return i
    
n=int(input())
a=input()
l=r=0
if n%2==0: l=r=n//2
else:
  l=(n//2)+1
  r=n//2
if a=='L': print(trai(l))
else:
  print(phai(r))
