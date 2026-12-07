def factorial(n: int) -> int:
    giai = 1
    for i in range(1,n+1):
      giai = giai * i
    return giai

n = int(input())
print(factorial(n))