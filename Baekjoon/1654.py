#2024 1 2
import sys

k, n = map(int, sys.stdin.readline().split())

Wires = [int(sys.stdin.readline().strip()) for _ in range(k)]

start = 1
end = max(Wires)
while start <= end:
    mid = (start + end) // 2
    cnt = 0
    for i in Wires:
        cnt += i // mid
    
    if cnt < n:
        end = mid-1
    else:
        start = mid+1
    

print(end)
        