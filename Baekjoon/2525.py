h, m = map(int, input().split())
d = int(input())

m+=d

if m>59:
    h+=m//60
    m=m%60
    if h>23:
        h=h-24

print(f'{h} {m}')


