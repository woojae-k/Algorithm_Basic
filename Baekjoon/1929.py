#2024 1 5 ~ 1 8
import sys

n, m = map(int, sys.stdin.readline().split())

for i in range(n, int(m**0.5)+1):
    k = 1
    prime = True
    while k < i-1:
        k += 1
        if i%k == 0:
            prime = False
            break
    if prime:
        print(i)


