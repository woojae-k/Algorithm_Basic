#2024 1 1
import sys

n = int(sys.stdin.readline().strip())
count = 0
r = 666

while True:
    if "666" in str(r):
        count += 1
    if count == n:
        break
    else:
        r += 1

print(r)

