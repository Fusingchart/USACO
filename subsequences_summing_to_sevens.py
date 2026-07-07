import sys

sys.stdin = open('div7.in', 'r')
sys.stdout = open('div7.out', 'w')

n = int(sys.stdin.readline())

first_occurrence = [-1] * 7

first_occurrence[0] = 0

current_prefix_sum = 0
max_length = 0

for i in range(1, n + 1):
    cow_id = int(sys.stdin.readline())

    current_prefix_sum = (current_prefix_sum + cow_id) % 7

    if first_occurrence[current_prefix_sum] == -1:
        first_occurrence[current_prefix_sum] = i
    else:
        length = i - first_occurrence[current_prefix_sum]
        if length > max_length:
            max_length = length

print(max_length)