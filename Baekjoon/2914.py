import math

a, i=map(int, input().split())

s=a*i

while True:
    s-=1
    test=math.ceil(s/a)
    if test!=i:
        break

print(s+1)


