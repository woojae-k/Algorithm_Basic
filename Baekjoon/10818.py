#2024 2 15

n = int(input())
l = list(map(int, input().split()))

max = min = l[0]

for a in l[1:]:
    if a > max:
        max = a
    if a < min:
        min = a
    
print(f"{min} {max}")

