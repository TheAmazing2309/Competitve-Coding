t = int(input())
for _ in range(t):
    n, m = map(int, input().lower().split())
    letters = set()
    for i in range(n):
        letters.add(input().lower()[0])
    done = False
    for i in range(m):
        word = input().lower()
        for letter in word:
            if done:
                break
            if letter not in letters:
                print("NO")
                done = True
    if not done:
        print("YES")
