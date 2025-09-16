#2024 1 8
import sys


n = int(sys.stdin.readline())
numbers = list(map(int, sys.stdin.readline().split()))
k = int(sys.stdin.readline())
l = list(map(int, sys.stdin.readline().split()))

numbers.sort()

for m in l:
    if numbers[0] <= m <= numbers[len(numbers)-1]:
        start = 0
        end = len(numbers)-1
        cnt = 0
        while True:
            mid = (start + end)//2
            cnt += 1
            if numbers[mid] == m:
                print(1)
                break
            elif numbers[mid] > m:
                end = mid
            elif numbers[mid] < m:
                start = mid
            if cnt == 20:
                print(0)
                break
    else:
        print(0)

            
            

    

