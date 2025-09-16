import sys
from collections import deque

sys.setrecursionlimit(10**4)

cost = 0

dy = (-1,0,1,0)
dx = (0,1,0,-1)

pt = deque([])
pumpkins = []

def check(y,x):
    for i in range(4):
        ny = y + dy[i]
        nx = x + dx[i]
        if not(0<=ny<row and 0<=nx<column):
            continue
        if (arr[ny][nx] !="*") and ([ny,nx] not in pumpkins):
            pt.append([ny,nx])
            pumpkins.append([ny,nx])

    if pt:
        y = pt[0][0]
        x = pt[0][1]
        pt.popleft()
        check(y, x)

row = int(input())
column = int(input())

arr = [list(input()) for _ in range(row)]
a = int(input())
b = int(input())

pumpkins.append([a,b])
check(y = a, x = b)

for i in pumpkins:
    if arr[i[0]][i[1]] == "S":
        cost+=1
    elif arr[i[0]][i[1]] == "M":
        cost+=5
    elif arr[i[0]][i[1]] == "L":
        cost+=10

print(cost)
