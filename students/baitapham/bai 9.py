def anh_xa(a,b):
  k=["false" for i in range(256)]
  t=["false" for i in range(256)]
  for i,j in zip(a,b):
    if k[ord(i)]=="false":
      k[ord(i)]=j
      if t[ord(j)]!="false": return False
      t[ord(j)]=i
    else:
      if k[ord(i)]!=j: return False
  return True
