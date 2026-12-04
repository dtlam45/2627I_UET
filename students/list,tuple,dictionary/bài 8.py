s=list(map(int,input().split()))
k=int(input())
b=[]
for i in range(len(s)-1):
  for j in range(i+1,len(s)):
    if s[i]+s[j]==k:
      if ((s[i],s[j]) in  b) ==False:
          b.append((s[i],s[j]))
print(sorted(b))  
