s = list(map(int, input().split()))
s.sort(reverse=True)

if s[0]==s[2]:
    print(10000+s[0]*1000)
elif s[0]==s[1] or s[1]==s[2]:
    print(1000+s[1]*100)
else:
    print(s[0]*100)




