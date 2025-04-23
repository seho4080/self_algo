N, M = map(int, input().split())
num_list = [int(input()) for _ in range(N)]
num_list.sort()

min_diff = float('inf')
left = 0
right = 0

while right < N:
    diff = num_list[right] - num_list[left]
    if diff < M:
        right += 1
    else:
        min_diff = min(min_diff, diff)
        left += 1

print(min_diff)
