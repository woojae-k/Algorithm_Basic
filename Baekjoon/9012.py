import sys

stack = []

n = int(sys.stdin.readline().strip())
for _ in range(n):
    ps = sys.stdin.readline().strip()
    cnt = 0
    for i in range(len(ps)):
        stack.append(ps[i])
        if ps[i] == "(":
            cnt += 1
            continue
        elif cnt > 0 and ps[i] == ")":
            stack.pop()
            stack.pop()
            cnt -= 1
    if stack:
        print("NO")
    else:
        print("YES")
    stack = []