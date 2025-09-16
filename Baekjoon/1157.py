s = input().upper()
s_list = list(set(s))
t = []

for i in s_list:
    t.append(s.count(i))


if t.count(max(t))>= 2:
    print('?')
else:
    print(s_list[t.index(max(t))])