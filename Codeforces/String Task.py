s = input()

s = list(s)

v = []

for i in range(len(s)):
    if s[i].lower() not in ['a', 'e', 'i', 'o', 'u', 'y']:
        v.append(s[i])

l = []

for i in range(len(v)):
    if v[i].isalpha() and v[i].lower() not in ['a', 'e', 'i', 'o', 'u', 'y']:
        l.append('.')
        l.append(v[i].lower())

    else:
        l.append(v[i])

for i in l:
    print(i, end='')
