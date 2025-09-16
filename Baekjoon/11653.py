num = int(input())
i = 2
r = num
l = list()

while r//i!=1:
    if r%i == 0:
        print(r)
        print(i)
        l.append(i)
        i=2
        r=r/i
    else: i +=1

l.sort()
print(l)