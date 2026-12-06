n=int(input())
def factorial(n):
  k=1
  if n>=1:
    for i in range(1,n+1):
      k*=i
    return(k)
  elif n==0:
    return(1)
print(factorial(n))