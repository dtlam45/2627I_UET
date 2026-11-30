n = int(input())
def collatz(n):
    count = 1
    while True:
        if n == 1:
            return count
        count += 1
        if n % 2 == 0:
            n = n/2
        else:
            n = 3*n + 1
result = list(map(collatz,range(1,n+1)))
k = max(result)
for i in range(len(result)):
    if result[i] == k:
        print(i+1, k)
        break