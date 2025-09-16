#2023 12 31
import sys

n = int(sys.stdin.readline())
words = set([sys.stdin.readline().strip() for _ in range(n)])

words = list(words)
words.sort()
words.sort(key=len)

for i in range(len(words)):
    print(words[i])