n = int(input())
l = [input() for i in range(n)]

for i in l:

    result = 0
    repeat = 0

    for k in range(len(i)):
        if i[k]=="O":
            repeat += 1
            result += repeat
        else:
            repeat = 0

    print(result)
