import sys
n = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
array = A
count = 0

# list cmd  = [l, r]
def L_swipe(array, l, r):
    for idx in range(l, r):
        array[idx] = array[l]
    return array
def R_swipe(array, l, r):
    for idx in range(l, r):
        array[idx] = array[r]
    return array

def check(A, B):
    ranges = []
    b_idx = 0
    while b_idx <= n:
        ranges.append([b_idx, b_idx+1])
        while True:
            if B[b_idx] == B[b_idx+1]:
                b_idx += 1
            else:
                ranges[-1][1] = b_idx
                break
    for b_range in ranges:
        pass
    return


if A == B:
    print("YES")
    print(0)
    sys.exit(0)

if len(set(B)) == len(B):
    print("NO")
elif n == 2:
    pass
elif n > 2:
    for i in range(1, n-1):
        if B[i] == B[i-1] or B[i] == B[i+1]:
            letter = B[i]
            break


