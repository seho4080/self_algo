from collections import deque

# 입력
N = int(input())
K = int(input())

apples = set()
for _ in range(K):
    r, c = map(int, input().split())
    apples.add((r - 1, c - 1))  # 0-index로 변환

L = int(input())
turns = dict()
for _ in range(L):
    t, d = input().split()
    turns[int(t)] = d

# 방향: 우(0), 하(1), 좌(2), 상(3)
dx = [0, 1, 0, -1]
dy = [1, 0, -1, 0]
direction = 0  # 처음에는 오른쪽

snake = deque()
snake.append((0, 0))
x, y = 0, 0
time = 0

while True:
    time += 1
    nx = x + dx[direction]
    ny = y + dy[direction]

    # 벽에 부딪힘
    if not (0 <= nx < N and 0 <= ny < N):
        break

    # 자기 몸에 부딪힘
    if (nx, ny) in snake:
        break

    snake.append((nx, ny))

    # 사과 있으면 → 안 줄임
    if (nx, ny) in apples:
        apples.remove((nx, ny))
    else:
        snake.popleft()  # 사과 없으면 → 꼬리 줄임

    x, y = nx, ny

    # 방향 전환 시간일 경우
    if time in turns:
        if turns[time] == 'L':
            direction = (direction - 1) % 4
        else:  # 'D'
            direction = (direction + 1) % 4

print(time)
