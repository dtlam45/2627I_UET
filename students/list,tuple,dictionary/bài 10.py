s=input().split()
d={}
for i in range(0,len(s)-1,2):
  d[s[i+1]]=s[i]
print(d)
