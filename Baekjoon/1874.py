#2024 1 5 ~ 1 8
import sys

n = int(sys.stdin.readline())
l = [int(sys.stdin.readline()) for _ in range(n)]

stack = []
cnt = 1
process = []
s = True

for i in l:
    while cnt<=i:
        stack.append(cnt)
        process.append("+")
        cnt += 1
    if stack[-1] == i:
        stack.pop()
        process.append("-")
    else:
        s = False
        break

if s:
    for _ in process:
        print(_)
else:
    print("NO")