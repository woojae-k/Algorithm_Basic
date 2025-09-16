N = int(input())
l = list(map(int, list(input().split())))
answer = [0]
test_list = []
test_answer = 0

for size in range(1, N):
    for idx in range(N-size):
        test = l[idx:idx+size+1]

        test_answer = sum(test[:(idx+size)/2])
        test_list.append(test_answer)
        test_answer = 0

    answer.append(min(test_list))
    test_list = []
    test_answer = 0

print(" ".join(map(str, answer)))

