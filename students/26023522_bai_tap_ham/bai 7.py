def sum_of_digits(n: int) -> int:
  tong=str(n)
  k=0
  for i in tong:
    k=k+int(i)
  return(k)
n = int(input())
print(sum_of_digits(n))