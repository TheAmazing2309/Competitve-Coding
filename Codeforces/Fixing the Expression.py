def do_thing(s):
    if s[1] == '=':
        if s[0] == s[2]:
            for i in s: print(i, end='')
        elif s[0] > s[2]:
            s[1] = '>'
            for i in s: print(i, end='')
        else:
            s[1] = '<'
            for i in s: print(i, end='')
    elif s[1] == '>':
        if s[0] > s[2]:
            for i in s: print(i, end='')
        elif s[0] == s[2]:
            s[1] = '='
            for i in s: print(i, end='')
        else:
            s[1] = '<'
            for i in s: print(i, end='')
    else:
        if s[0] < s[2]:
            for i in s: print(i, end='')
        elif s[0] == s[2]:
            s[1] = '='
            for i in s: print(i, end='')
        else:
            s[1] = '>'
            for i in s: print(i, end='')
        
        




t = int(input())
for i in range(t):
    s = list(input())
    s[0] = int(s[0])
    s[2] = int(s[2])
    do_thing(s)
    print('')
