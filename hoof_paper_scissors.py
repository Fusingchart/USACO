n = int(input())

p = [0] * (n + 1)
r = [0] *  (n + 1)
s = [0] * (n + 1)

for i in range(1, n + 1):
    opponent = input()

    s[i] = r[i - 1] + (1 if opponent == 'P' else 0)
    p[i] = p[i - 1] + (1 if opponent == 'H' else 0)
    r[i] = r[i - 1] + (1 if opponent == 'S' else 0)

max_won = 0
for lower in range(0, n - 1):
    for upper in range(1, n):
        games_won = max(s[lower], p[lower], r[lower]) + max[s[upper] - s[lower], p[upper] - p[lower], r[upper] - r[lower]]

        if games_won > max_won:
            max_won = games_won

print(max_won)