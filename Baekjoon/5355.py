# 테스트 케이스의 개수 T
# 수학식 l



t = int(input())

for i in range(t):
    l = list(input().split())
    r = float(l[0])
    for o in l[0:]:
        if o == '@':
            r=r*3
        if o =='%':
            r+=5
        if o =='#':
            r-=7
    print("%0.2f"%round(r, 2))

