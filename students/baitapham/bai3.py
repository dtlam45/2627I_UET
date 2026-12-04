from math import sqrt
def snt(a):
  for i in range(2,int(sqrt(a)+1)):
    if a%i==0:
      return False
  return a>1
