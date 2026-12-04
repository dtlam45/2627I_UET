def nhi_phan(n):
  if n==0: return "0"
  k=""
  while n!=0:
    r=n%2
    k+=str(r)
    n//=2
  return k[::-1]
def nho(a,b):
  if a<b: return a
  else: return b
def hamming(a,b):
  s1=nhi_phan(a)
  s2=nhi_phan(b)
  if len(s2)<len(s1):
    s2="0"*(len(s1)-len(s2))+s2
  else:
    s1="0"*(len(s2)-len(s1))+s1
  cnt=0
  for i in range(len(s1)):
    if s1[i]!=s2[i]: cnt+=1
  return cnt

  
  
