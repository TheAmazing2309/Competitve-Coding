n, m, a = map(int, input().split())
l = m//a
if m % a != 0: l = m//a+1
r = n//a
if n % a != 0: r = n//a+1
print(r*l)
