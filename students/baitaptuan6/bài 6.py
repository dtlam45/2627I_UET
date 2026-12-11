def tang(a):
  for i in range(len(a)-1):
    if a[i]>=a[i+1]:
      return False
  return True
def giam(a):
  for i in range(len(a)-1):
    if a[i]<=a[i+1]:
      return False
  return True
def vodanh(a):
  if len(a)==1: return True
  if (not tang(a)) and (not giam(a)): return True
a=list(map(int,input().split()))
if vodanh(a):
  print("Vo danh")
else:
  if tang(a):
    print("Tang")
  else:
    print("Giam")
