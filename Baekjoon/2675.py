#테스트의 개수 t
#반복 횟수 r = l[i][0]
#문자열 s = l[i][1]


t = int(input())
l = [list(input().split()) for _ in range(t)]

for i in range(t):
    for s in range(len(l[i][1])):
        print(l[i][1][s]*int(l[i][0]), end='')
    print()