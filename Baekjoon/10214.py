n = int(input())

for i in range(n):

    y = 0
    k = 0
    for j in range(9):
        Y, K = list(map(int,input().split()))

        y +=Y
        k +=K

    if y>k:
        print("Yonsei")
    elif y<k:
        print("Korea")
    elif y==k:
        print("Draw")