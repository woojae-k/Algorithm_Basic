
a, b = list(map(int, input().split()))

while a!=0:

    if b % a == 0:
        print("factor")
    elif a % b == 0:
        print("multiple")
    else:
        print("neither")

    a, b = list(map(int, input().split()))
