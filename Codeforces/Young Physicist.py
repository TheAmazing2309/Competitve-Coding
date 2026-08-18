n = int(input())
l = []
b = True
for i in range(n):
    l.append(input().split())
for j in range(3):
    s = 0
    for i  in range(n):
        s += int(l[i][j])
    if s != 0:
        print('NO')
        b = False
        break
if b:
    print('YES')
