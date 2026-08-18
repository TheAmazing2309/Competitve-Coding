m, n = map(int, input().split())

o = 0

if n % 2 == 0:  
    o += m*(n//2)
    print(o)
else:
    o += m*(n//2)
    o += m//2
    print(o)
