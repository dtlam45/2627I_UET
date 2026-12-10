def fib(n: int) -> int:
    # Add your code here
  if n==0: return 0
  if n==1 or n==2: return 1
  f1=1
  f2=1
  for i in range(3,n+1):
    k=f2
    f2=f1+f2
    f1=k
  return f2

n = int(input())
print(fib(n))
