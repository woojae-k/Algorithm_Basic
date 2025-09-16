n = int(input())
l = [list(map(int, input().split())) for i in range(n)]

for i in range(n):
    if l[i][1] > l[i][0]+l[i][2]:
        print("advertise")
    elif l[i][1] == l[i][0] + l[i][2]:
        print("does not matter")
    else:
        print("do not advertise")
