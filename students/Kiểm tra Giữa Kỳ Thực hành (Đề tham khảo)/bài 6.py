def process_scores(data): 
    # Add your code here 
  if len(data)==0: return (0.0,[])
  sum=0
  for i in data:
    sum+=i[1]
  sum/=len(data)
  sum=round(sum,2)
  a=[]
  for i in data:
    if i[1]>=sum:
      a.append(i[0])
  a=sorted(a)
  return (sum,a)

data = eval(input())
print(process_scores(data))
