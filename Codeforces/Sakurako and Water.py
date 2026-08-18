def func(l):
    coun = 0
    for i in range(len(l)):
        r = i
        c = 0
        d = [0]
        while r <= len(l)-1 and c <= len(l)-1:
            d.append(l[r][c])
            r += 1
            c += 1
        coun += -min(d)
    for i in range(1, len(l)):
        r = 0
        c = i
        d = [0]
        while r <= len(l)-1 and c <= len(l)-1:
            d.append(l[r][c])
            r += 1
            c += 1
        coun += -min(d)
    return coun

t = int(input())
for i in range(t):
    n = int(input())
    l = []
    for i in range(n):
        l.append(list(map(int, input().split())))
    print(func(l))
