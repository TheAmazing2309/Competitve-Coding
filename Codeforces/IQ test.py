n = int(input())
arr = list(map(int, input().split()))
evens = 0
odds = 0
leven = 1
lodd = 1
for i in arr:
	if i % 2 == 0:
		evens += 1
		leven = arr.index(i) +1
	else:
		odds += 1
		lodd = arr.index(i) +1
if evens > odds:
	print(lodd)
else:
	print(leven)
