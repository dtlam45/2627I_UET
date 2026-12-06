def is_isomorphic(a: str, b: str) -> bool:
    # Add your code here
  if len(a)!=len(b):
    return(False)
  else:
    for i in range(len(b)):
      if a.index(a[i])!=b.index(b[i]):
        return False
    return(True)

a, b = input().split()
print(is_isomorphic(a, b))