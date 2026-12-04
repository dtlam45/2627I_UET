a=list(map(int,input().split()))
d={'positives' : 0, 'negatives':0, 'zeros':0}
for i in a:
  if i>0:
    d['positives']+=1
  else:
    if i<0:
      d['negatives']+=1
    else: d['zeros']+=1
print(d)
