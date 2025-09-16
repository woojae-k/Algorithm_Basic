n = int(input())
s = 0   #결과 값
k = 0   #계산 값
l = [list(map(int, input().split())) for i in range(n)]

for i in l:
    i.sort(reverse=False)


for i in range(n):
    if l[i][0] == l[i][2]:
        k = 10000+1000*l[i][0]
    elif l[i][0] == l[i][1] or l[i][1] == l[i][2]:
        k = 1000+l[i][1]*100
    else:
        k = l[i][2]*100

    if k >= s:
        s = k

print(s)


