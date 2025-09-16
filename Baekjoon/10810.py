#12/14 2023

n, m = list(map(int, input().split()))
l = [list(map(int, input().split())) for _ in range(m)]

s = [0 for _ in range(n)]



for trial in l:
    for bracket in range(trial[0],trial[1]+1):
        s[bracket-1] = trial[2]

for _ in s:
    print(_, end="")