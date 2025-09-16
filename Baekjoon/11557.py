n = int(input())

for _ in range(n):
    N = int(input())
    l = [list(input().split()) for i in range(N)]

    s = 0
    for i in range(1, N):
        if int(l[i][1]) > int(l[s][1]):
            s = i

    print(l[s][0])




