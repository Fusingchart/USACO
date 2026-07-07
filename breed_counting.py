h_prefix = []
g_prefix = []
j_prefix = []

n, q = map(int, input().split())

breed_id = int(input())
if breed_id == 1:
    h_prefix.append(1)
    g_prefix.append(0)
    j_prefix.append(0)

elif breed_id == 2:
    h_prefix.append(0)
    g_prefix.append(1)
    j_prefix.append(0)

elif breed_id == 3:
    h_prefix.append(0)
    g_prefix.append(0)
    j_prefix.append(1)

for i in range(n - 1):
    breed_id = int(input())

    if breed_id == 1:
        h_prefix.append(h_prefix[i] + 1)
        g_prefix.append(g_prefix[i])
        j_prefix.append(j_prefix[i])

    elif breed_id == 2:
        h_prefix.append(h_prefix[i])
        g_prefix.append(g_prefix[i] + 1)
        j_prefix.append(j_prefix[i])

    elif breed_id == 3:
        h_prefix.append(h_prefix[i])
        g_prefix.append(g_prefix[i])
        j_prefix.append(j_prefix[i] + 1)

answers = []

for m in range(q):
    lower, upper = map(int, input().split())

    answers.append(str(h_prefix[upper] - h_prefix[lower]) + " " + str(g_prefix[upper] - g_prefix[lower]) + " " + str(j_prefix[upper] - j_prefix[lower]))

for answer in answers:
    print(answer)