# 2024 02 20



ans = []
cnt = 0

def dfs(y, x):
    dy = (-1, 0, 1, 1, 1, 0, -1, -1)
    dx = (-1, -1, -1, 0, 1, 1, 1, 0)
    
    arr[y][x] = 0

    for i in range(8):
        ny = y + dy[i]
        nx = x + dx[i]
        if 0 <= ny < h and 0 <= nx < w:
            if arr[ny][nx] == 1:
                dfs(ny, nx)


while True:

    w, h = map(int, input().split())
    if w == 0 or h == 0:
        break

    arr = [list(map(int, input().split())) for _ in range(h)]

    for i in range(h):
        for k in range(w):
            if arr[i][k] == 1:
                cnt += 1
                dfs(y = i,x = k)
    ans.append(cnt)
    cnt = 0
    
for _ in ans:
    print(_)