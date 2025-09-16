d = input()
r = 10


for n in range(1, len(d)):
    if d[n] != d[n-1]:
        r+=10
    else:
        r+=5
print(r)



