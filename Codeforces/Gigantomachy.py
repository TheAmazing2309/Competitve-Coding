def surv(L):
    out = 0
    for i in range(len(L)):
        if i != len(L) - 1:
            out += (L[i] - L[i+1] + 1)
        else:
            out += L[i]
    return out

t = int(input())
for _ in range(t):
    n, m = map(int, input().split())
    bea = surv(list(map(int, input().split())))
    ver = surv(list(map(int, input().split())))
    print(2 if (ver-bea)>=1 else 1)
