x,y=map(int,input().split())
def hamming_distance(x,y):
  hha=0
  while x>0 or y>0:
    if (x%2) != (y%2):
      hha+=1
    x=x//2
    y=y//2
  return hha
print(hamming_distance(x,y))