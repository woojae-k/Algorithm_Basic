import sys

while True:
    a, b, c = sorted(list(map(int, sys.stdin.readline().split())))
    if a == 0 and b == 0 and c == 0:
        break
    else:
        print("right" if c**2 == a**2 + b**2 else "wrong")

