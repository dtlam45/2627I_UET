def sum_scores_by_course(records):
    d={}
    for i in records:
      if not (i[0] in d):
        d[i[0]]=i[1]
      else: d[i[0]]+=i[1]
    return d
a=int(input())
records=[]
for i in range(a):
  s=input().split()
  records.append((s[0],int(s[1])))
d=sum_scores_by_course(records)
for k,v in d.items():
  print(f"{k} {v}")
  
