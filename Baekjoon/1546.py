#2024 1 1
import sys
a = 0
n = int(sys.stdin.readline())
l = list(map(int, sys.stdin.readline().split()))
m = max(l)

for i in range(n):
    l[i] = l[i]/m*100

for i in l:
    a += i
    
print(a/n)