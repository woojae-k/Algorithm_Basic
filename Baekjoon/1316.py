n = int(input())
gw = n

for _ in range(n):
    s = input()
    for i in range(len(s)-1):
        if s[i] == s[i+1] :
                continue
        elif s[i] in s[i+1:] :
            gw -= 1
            break

print(gw)