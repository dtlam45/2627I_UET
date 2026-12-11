import ast
d1=ast.literal_eval(input().strip())
d2=ast.literal_eval(input().strip())
for k,v in d2.items():
  if d1.get(k)==None:
    d1[k]=v
  else:
    d1[k]+=v
sorted(d1.keys())
print(d1)
