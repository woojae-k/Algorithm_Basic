case = int(input())
a = [list(input()) for _ in range(case)]

for i in range(case):
    result=int(a[i][0]) + int(a[i][2])
    print('Case #{i+1}: {result}')



