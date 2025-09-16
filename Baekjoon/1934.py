n = int(input())
l = [list(input().split()) for _ in range(n)]

for i in range(n):
    l[i] = list(map(int, l[i]))

for k in range(n):
    for i in range(1, l[k][0] + 1):
        if (l[k][0] % i == 0) & (l[k][1] % i == 0):
            gcd = i
    print(int(l[k][0]*l[k][1]/gcd))


