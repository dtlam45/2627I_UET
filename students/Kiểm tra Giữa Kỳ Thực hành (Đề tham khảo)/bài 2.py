a,b,c=map(int,input().split())
if not (a+b>c and a+c>b and b+c>a):
  print("Khong phai tam giac")
else:
  if a==b==c:
    print("Tam giac deu")
  else:
    if a==b or a==c or b==c:
      print("Tam giac can")
    else:
      print("Tam giac thuong")
