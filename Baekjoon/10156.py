d = int(input())
l = list(list(map(int, input().split())) for i in range(d))

for i in l:
    i.sort(reverse=False)
    print(i)

print(l)





