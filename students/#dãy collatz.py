#dãy collatz
n=int(input())
s=[]
if n==1:
    print (1,1)
else:
    for i in range (1,n+1):
        x=i
        count=1
        while True:
            if x%2==0:
                x=x/2
                count+=1
            else:
                x=3*x+1
                count+=1
            if x==1:
                break
        s.append(count)
    print (s)
    k=max(s)
    for o in range(len(s)):
        if s[o]==k:
            print (o+1,k)


