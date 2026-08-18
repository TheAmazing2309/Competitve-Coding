t = int(input())
for _ in range(t):
    n = int(input())
    depths = [0 for i in range(n)]
    parents = list(map(int, input().split()))
    for i in range(n-1):
        depths[i+1] = depths[parents[i]-1] + 1
    m = int(input())
    dams = list(map(int, input().split()))
    shallow = dams[0]
    for i in range(m):
        if depths[shallow-1] > depths[dams[i]-1]:
            shallow = dams[i]
    print(m-1, end = " ")
    print(*(dam for dam in dams if dam != shallow))
