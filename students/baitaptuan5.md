#Tuan 5
#Bai 1
def MaxOf(a,b):
    if a<b:
        return b
    elif a>b:
        return a
a , b = map(int,input().split())
print(MaxOf(a,b))

#Bai 2
def swap(a,b):
    return b , a
a , b = map(int,input().split())
print(swap(a,b))

#Bai 3
n = int(input())
if n < 2:
    print(False)
else:
    snt = True
    i = 2
    while i*i <= n:
        if n % i == 0:
            snt = False
            break
        i += 1
    print(snt)

#Bai 4
def perfect(n:int) ->bool:
    if n <= 1:
        return False
    tong = 1
    i = 2
    while i * i <= n :
        if n%i==0:
            tong += i
        if i * i != n:
            tong += n // i
    i += 1
    return tong == n
n = int(input())
print(perfect(n))

#Bai 5
#Em can chua bai a

#Bai 6
def facto(n):
    if n < 0:
        return False
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

#Bai 7
#Em can chua bai a

#Bai 8
def sumnum(n: int) -> int:
    tong = 0
    while n > 0:
        tong += n % 10
        n //= 10 
    return tong

# Chạy thử
n = int(input())
print(sumnum(n))
