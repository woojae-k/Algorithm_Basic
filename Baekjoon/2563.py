# n = int(input())
# papers = [list(map(int, input().split())) for _ in range(n)]
# area = 0

# for i in range(n):
#     x, y = papers[i]
#     for k in range(n-1):
#         if x > papers[k][0]-10 and x < papers[k][0]+10 and y > papers[k][1]-10 and y < papers[k][1]+10:
#             area += abs(x-papers[k][0]) * abs(y-papers[k][1])

# print(area)

n = int(input())
array = [[0]*100 for _ in range(100)]
area = 0
for _ in range(n):
    x, y = list(map(int, input().split()))

    for i in range(y, y+10):
        for k in range(x, x+10):
            array[i][k]=1

for i in range(100):
    for k in range(100):
        if array[i][k]==1:
            area +=1

print(area)

#그냥 콘솔창에서 100*100 평면 그리고 싶어서 해본거
# for y in range(100):
#     for x in range(100):
#         print(array[99-y][x], end="")
#     print()   
