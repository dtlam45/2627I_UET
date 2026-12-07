def sum_of_digits(n: int) -> int:
    x = str(n)
    sum = 0
    for i in x:
      sum = sum + int(i)
    return sum

a = int(input())
print(sum_of_digits(a))