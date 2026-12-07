def is_perfect_number(x:int) -> bool:
  tong = 0
  for i in range(1,x):
    if x % i == 0:
      tong = tong + i
  if tong == x:
    return True
  else:
    return False
x = int(input())
print(is_perfect_number(x))