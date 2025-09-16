l = [input() for _ in range(5)]

n = max(list(map(len, l)))

for i in range(n):
    for k in range(5):
        if len(l[k]) < i+1:
            pass
        else:
            print(l[k][i], end="")
    # if len(l[0]) < i:
    #     pass
    # else:
    #     print(l[0][i], end="")
    # if len(l[1]) < i:
    #     pass
    # else:
    #     print(l[0][i], end="")
    # if len(l[2]) < i:
    #     pass
    # else:
    #     print(l[0][i], end="")
    # if len(l[3]) < i:
    #     pass
    # else:
    #     print(l[0][i], end="")
    # if len(l[4]) < i:
    #     pass
    # else:
    #     print(l[0][i], end="")
