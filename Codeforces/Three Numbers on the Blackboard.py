t = int(input())

for i in range(t):
    a, b, c = map(int, input().split())
    pq = sorted([a,b,c])
    print(min(pq[1],pq[2]-pq[0]))
