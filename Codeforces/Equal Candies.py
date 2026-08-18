t = int(input())
for i in range(t):
    n = int(input())
    ls = [int(i) for i in input().split()]
    print(sum(ls)-min(ls)*len(ls))
