case = int(input())
a = [list(input()) for _ in range(case)]

for i in range(case):
    result=int(a[i][0]) + int(a[i][2])
    print('Case #{0}: {1} + {2} = {3}'.format(i+1,a[i][0],a[i][2],result))