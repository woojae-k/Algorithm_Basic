#2023 12 30 
import sys

les = 32
board = [['B', 'W', 'B', 'W', 'B', 'W', 'B', 'W'],
         ['W', 'B', 'W', 'B', 'W', 'B', 'W', 'B'],
         ['B', 'W', 'B', 'W', 'B', 'W', 'B', 'W'], 
         ['W', 'B', 'W', 'B', 'W', 'B', 'W', 'B'], 
         ['B', 'W', 'B', 'W', 'B', 'W', 'B', 'W'], 
         ['W', 'B', 'W', 'B', 'W', 'B', 'W', 'B'], 
         ['B', 'W', 'B', 'W', 'B', 'W', 'B', 'W'], 
         ['W', 'B', 'W', 'B', 'W', 'B', 'W', 'B']]

n, m = map(int, sys.stdin.readline().split())
inp = []
for _ in range(n):
    inp.append(list(sys.stdin.readline().strip()))

def check(y, x):
    ct1 = 0
    for i in range(8):
        for k in range(8):
            if inp[y+i][x+k] == board[i][k]:
                ct1 += 1

    return min(ct1, 64-ct1)

for i in range(n-7):
    for k in range(m-7):
        les = min(les, check(i, k))
        
print(les)