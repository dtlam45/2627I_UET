a=input()
b=input().split("-")
c=int(input())
d={}
if c-int(b[2])>0:
  d["name"]=a
  d["age"]=c-int(b[2])
  print(d)
else:
  print(f"Calculated age is negative ({c-int(b[2])})!")
