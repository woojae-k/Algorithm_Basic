import sys
n = int(input())
table = [int(sys.stdin.readline().strip()) for _ in range(n)]
answer = 0
for idx in range(n//2):
    if table[idx] == table[idx+n//2]:
        answer += 1

print(answer*2)