import sys
count = 0

x_number = int(input()) # 같이 해야하는 애들
xList = [sys.stdin.readline().strip().split() for _ in range(x_number)]
y_number = int(input()) # 같이 하면 안되는 애들
yList = [sys.stdin.readline().strip().split() for _ in range(y_number)]
g = int(input()) # 그룹 현황

for _ in range(g):
    gList = sys.stdin.readline().strip().split()
    for x in xList:
        if x[0] in gList:
            if x[1] in gList:
                break
            else:
                count += 1

    for y in yList:
        if y[0] in gList or y[1] in gList:
            if y[0] in gList and y[1] in gList:
                count += 1
            else:
                break

print(count)