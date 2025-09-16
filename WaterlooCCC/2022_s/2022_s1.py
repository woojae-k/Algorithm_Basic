n = int(input())
answer = 0

for i in range(n//5 + 1):
    if (n-(5*i))%4 == 0:
        answer += 1

print(answer)
