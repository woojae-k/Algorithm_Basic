import sys

while True:
    n = sys.stdin.readline().strip()

    if n == "0":
        break
    else:
        n = list(n)

    rn = []

    for i in range(len(n)):
        rn.append(n[-i-1])
    
    if rn == n:
        print("yes")
    else:
        print("no")