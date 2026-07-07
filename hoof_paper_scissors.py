import sys

sys.stdin = open('hps.in', 'r')
sys.stdout = open('hps.out', 'w')

n = int(input())

p = [0] * (n + 1)
r = [0] * (n + 1)
s = [0] * (n + 1)

for i in range(1, n + 1):
    opponent = input().strip()

    s[i] = s[i - 1] + (1 if opponent == 'P' else 0)
    p[i] = p[i - 1] + (1 if opponent == 'H' else 0)
    r[i] = r[i - 1] + (1 if opponent == 'S' else 0)

max_won = 0

for i in range(0, n + 1):
    wins_before = max(s[i], p[i], r[i])
    wins_after = max(s[n] - s[i], p[n] - p[i], r[n] - r[i])

    games_won = wins_before + wins_after

    if games_won > max_won:
        max_won = games_won

print(max_won)