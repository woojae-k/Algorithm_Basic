s = int(input())
r = 0
n = 0

while r<s:
    n+=1
    r+=n

if r==s:
    print(n)
else:
    print(n-1)


