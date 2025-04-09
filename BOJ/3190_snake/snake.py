# 이거 처음부터 천천히 만들면 됨! 

# 게임 종료 조건
# 벽 부딪히기
# 자기 자신의 몸과 머리 부딪히기

# 사과를 먹으면 몸길이가 늘어남

# 일단 queue로 시작하는거고 게임 시작하면 되는거고

# 사과를 먹으면, 몸 길이가 1 늘어남

# 늘렸다가 줄였다가 반복하기
# 사과 먹으면 안 줄이기 

# 방향전환 L, D : 왼쪽, 오른쪽
# 그냥 상태를 나타내는 거 하나 정해 놓고 상태를 바꿔주기만 하면 됨 
# 상태가 TRUE일 떄는 열을 횡단하고 FALSE일 떄는 행을 횡단하고
# 가중치만 바꿔주면 + - 이걸로

# X초 뒤에 방향을 바꿈 L or D

from collections import deque

# 맵 크기 
N = int(input())
# 사과 갯수
K = int(input())
# 사과 위치
apple_location =[list(map(int, input().split())) for _ in range(K)]
# 방향 전환
L = int(input())
# 방향전환 정보들 
turn_time = [list(map(str, input().split())) for _ in range(L)]
turn_time = [(int(x), c) for x, c in turn_time]
turn_time.sort()  # 시간 순 정렬
# 초기 상태
start = (0, 0)
# 열: True, 행: False
state = True  
# 오른쪽: +1, 왼쪽: -1
direction = 1  

snake = deque()
snake.append(start)

# 시간 초
time = 0
# 현재 대가리 위치
x, y = 0, 0
# 방향 전환 시그널?
idx = 0  

DIRECTIONS = [
    (True, 1),   # →
    (False, 1),  # ↓
    (True, -1),  # ←
    (False, -1)  # ↑
]

while True:
    # 냅다 시간 더 해 버리기~
    time += 1

    # 다음 위치 계산
    # 열 횡단
    if state:
        ny = y + direction
        nx = x
    # 행 횡단
    else:
        ny = y
        nx = x + direction

    # 벽에 부딪히면 종료
    if nx < 0 or nx >= N or ny < 0 or ny >= N:
        break

    # 자기 몸에 부딪히면 종료
    if (nx, ny) in snake:
        break

    # 머리 이동
    snake.append((nx, ny))

    # 사과를 먹은 경우
    if [nx + 1, ny + 1] in apple_location:
        apple_location.remove([nx + 1, ny + 1])
        # 몸 길이 증가 → 꼬리 안 줄임
    else:
        # 사과 없으면 몸 줄임
        snake.popleft()

    # 위치 갱신
    x, y = nx, ny

    # # 방향 전환 시
    # if idx < len(turn_time) and time == turn_time[idx][0]:
    #     rot = turn_time[idx][1]
    #     state = not state
    #     if rot == 'L':
    #         # 방향 바꿔 버리기 ~
    #         direction *= -1
    #     # 'D'는 방향 유지
    #     idx += 1

    # 방향 전환 시 (딕셔너리로 하면 더 편함)
    if idx < len(turn_time) and time == turn_time[idx][0]:
        rot = turn_time[idx][1]
        i = DIRECTIONS.index((state, direction))
        if rot == 'L':
            i = (i - 1) % 4
        else:  # 'D'
            i = (i + 1) % 4
        state, direction = DIRECTIONS[i]
        idx += 1

print(time)
