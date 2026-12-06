x=int(input())
def is_prime_number(x):
  if x>=2:
    for i in range(2,x):
      if x%i==0:
        return(False)
    return(True)
  else:
      return(False)
print(is_prime_number(x))