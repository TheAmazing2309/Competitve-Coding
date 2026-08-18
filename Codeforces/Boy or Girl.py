unc = [];
s = list(input())
for i in s:
	if i not in unc:
		unc.append(i)
if len(unc) % 2 == 0:
	print('CHAT WITH HER!')
else:
	print("IGNORE HIM!")
