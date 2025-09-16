s = input()
rs = ''
for i in s:
    rs = i + rs
if s == rs:
    print(1)
else:
    print(0)