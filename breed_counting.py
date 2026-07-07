import sys

sys.stdin = open('bcount.in', 'r')
sys.stdout = open('bcount.out', 'w')

n, q = map(int, sys.stdin.readline().split())

h = [0] * (n + 1)
g = [0] * (n + 1)
j = [0] * (n + 1)

for i in range(1, n + 1):
    breed = int(sys.stdin.readline())

    h[i] = h[i - 1] + (1 if breed == 1 else 0)
    g[i] = g[i - 1] + (1 if breed == 2 else 0)
    j[i] = j[i - 1] + (1 if breed == 3 else 0)

for _ in range(q):
    lower, upper = map(int, sys.stdin.readline().split())

    ans_h = h[upper] - h[lower - 1]
    ans_g = g[upper] - g[lower - 1]
    ans_j = j[upper] - j[lower - 1]

    print(f"{ans_h} {ans_g} {ans_j}")