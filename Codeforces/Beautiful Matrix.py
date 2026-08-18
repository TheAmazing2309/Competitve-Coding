m = []
for i in range(5):
    m.append(list(map(int, input().split())))

c = []

for i in range(5):
    for j in range(5):
        if m[i][j] == 1:
            c.append(i+1)
            c.append(j+1)

print(abs(c[1]-3)+abs(c[0]-3))
