t = int(input())
l = []
c = 0
for i in range(t):
    ls = [int(i) for i in input().split()]
    l.append(ls)

for i in l:
    if sum(i) >= 2:
        c+=1
print(c)
