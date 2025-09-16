
s = list()
result = 0

n = int(input())

while n!=-1:

    for i in range(1, n // 2 + 1):
        if n % i == 0:
            s.append(i)
    s.sort()

    for i in s:
        result += i
    if n == result:
        s = list(map(str, s))
        print(f"{n} = " + " + ".join(s))
    else:
        print(f"{n} is NOT perfect.")

    s=[]
    result=0
    n = int(input())



