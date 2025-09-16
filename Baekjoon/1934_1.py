import math

n = int(input())
l = [list(input().split()) for _ in range(n)]

for i in range(n):
    l[i] = list(map(int, l[i]))

for k in range(n):
    print(int(l[k][0]*l[k][1]/math.gcd(l[k][0],l[k][1])))

