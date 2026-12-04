from math import sqrt
def perfect(a):
  if a<=0: return False
  sum=1
  for i in range(2,int(sqrt(a)+1)):
    if a%i==0:
      if i!=a/i:
        sum+=i+(a/i)
      else:
        sum+=i
  return sum==a
