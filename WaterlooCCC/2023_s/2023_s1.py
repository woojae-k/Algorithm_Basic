c = int(input())
up = list(map(int, input().split()))
down = list(map(int, input().split()))
count = 0

def check(i):
    global count
    if up[i] == 1:
        count += 3
        if up[i - 1] == 1:
            count -= 1
        if up[i + 1] == 1:
            count -= 1
    if down[i] == 1:
        count += 3
        if down[i - 1] == 1:
            count -= 1
        if down[i + 1] == 1:
            count -= 1
# 길이가 1인 경우
if c == 1:
    if up[0] == 1:
        count += 3
        if down[0] == 1:
            count -= 1

    if down[0] == 1:
        count += 3
        if up[0] == 1:
            count -= 1

else:

    if up[0] == 1:
        count += 3
        if up[1] == 1:
            count-= 1
        if down[0] == 1:
            count -= 2

    if down[0] == 1:
        count += 3
        if down[1] == 1:
            count -= 1

    if up[-1] == 1:
        count += 3
        if up[-2] == 1:
            count -= 1
        if down[-1] == 1 and c % 2 != 0:
            count -= 2

    if down[-1] == 1:
        count += 3
        if down[-2] == 1:
            count -= 1

    for i in range(1, c-1):
        # 엇갈린 경우
        if i%2 != 0:
            check(i)
        # 맞닿은 경우
        else:
            check(i)
            if up[i] == down[i] == 1:
                count -= 2

print(count)