m = list(int(input()) for i in range(5))
r = 0

for i in m:
    if i < 40:
        r +=40
    else:
        r +=i

print(int(r/5))