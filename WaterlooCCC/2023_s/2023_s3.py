
# n Row, m Column
# r Ryo number, C Kita number
n, m, r, c = list(map(int, input().strip().split()))

graph = [["a"] * m for i in range(n)]

def output(graph):
    for item in graph:
        print("".join(item))

output(graph)