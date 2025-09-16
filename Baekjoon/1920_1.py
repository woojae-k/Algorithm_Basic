#2024 1 12
import sys
n = int(sys.stdin.readline())
numbers = list(map(int, sys.stdin.readline().split()))
m = int(sys.stdin.readline())
l = list(map(int, sys.stdin.readline().split()))

numbers.sort()

for i in l:
    start = 0
    end = n-1
    st = 0
    while start <= end:
        mid = (start+end)//2
        if numbers[mid] == i:
            st = 1
            break
        elif numbers[mid] > i:
            end = mid - 1
        elif numbers[mid] < i:
            start = mid + 1
    print(st)
