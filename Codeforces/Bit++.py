n = int(input())
x = 0
for i in range(n):
    a = list(input())
    if '+' in a:
        x += 1
    else:
        x -= 1
print(x)
