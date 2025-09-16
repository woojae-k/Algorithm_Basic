import sys

T, N = list(map(int, input().strip().split()))

def check(s, heavyLetters):
    global N

    for idx in range(N-2):
        if s[idx] in heavyLetters and s[idx+2] in heavyLetters:
            continue
        elif s[idx] not in heavyLetters and s[idx+2] not in heavyLetters:
            continue
        else:
            return False
    if s[-2] in heavyLetters and s[-1] in heavyLetters:
        return False
    elif s[-2] not in heavyLetters and s[-1] not in heavyLetters:
        return False
    return True

for _ in range(T):
    s = sys.stdin.readline().strip()
    str_list = list(s)
    str_set = set(s)


    for i in str_set:
        str_list.remove(i)
    heavyLetters = list(set(str_list))

    if check(s, heavyLetters):
        print("T")
    else:
        print("F")