#2024 1 2
import sys
import math

N = int(sys.stdin.readline())
fN = math.factorial(N)
cnt = 0

while True:
    if fN%10 != 0:
        break
    else:
        fN = fN//10
        cnt += 1

print(cnt)
