def is_perfect_number(x):
    uoc = 0
    for i in range(1, x):
        if x % i == 0:
            uoc = uoc + i
    if uoc == x:
        return (True)
    return (False)


x = int(input())
print(is_perfect_number(x))