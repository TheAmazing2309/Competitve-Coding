words = []
n = int(input())
for i in range(n):
    words.append(input())

for word in words:
    if len(word) <= 10:
        print(word)
    else:
        word = list(word)
        w = ''
        w += word[0]
        w += str(len(word)-2)
        w += word[len(word)-1]
        print(w)
        
