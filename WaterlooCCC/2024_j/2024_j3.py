import sys

n = int(input())
cnt = 0
arr = [int(sys.stdin.readline().strip()) for _ in range(n)]

marks = set(arr)
marks = list(marks)

marks.sort(reverse = True)
bronze = marks[2]

for i in range(n):
    if arr[i] == bronze:
        cnt += 1

print(f"{bronze} {cnt}")




