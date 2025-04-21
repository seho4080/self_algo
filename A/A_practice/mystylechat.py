import sys
import copy

sys.stdin = open("sample_input.txt")
input = sys.stdin.readline

directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]

T = int(input())
# T = 1  # 테스트 고정

# 전역 결과 저장용
min_cost = float('inf')

def dfs(cost, to_connect, connect_map):
    global min_cost

    # 종료 조건
    if not to_connect:
        min_cost = min(min_cost, cost)
        return

    cx, cy = to_connect[-1]
    rest = to_connect[:-1]

    for dx, dy in directions:
        # 가장자리면 패스 (사실 to_connect 만들 때 제외하므로 생략해도 됨)
        if cx == 0 or cy == 0 or cx == N-1 or cy == N-1:
            continue

        temp_x, temp_y = cx, cy
        path = []

        while True:
            temp_x += dx
            temp_y += dy
            if not (0 <= temp_x < N and 0 <= temp_y < N):
                break
            if connect_map[temp_x][temp_y] == 1:
                path = []
                break
            path.append((temp_x, temp_y))

        # 연결 가능한 경우에만
        if path:
            for x, y in path:
                connect_map[x][y] = 1
            dfs(cost + len(path), rest, connect_map)
            # 백트래킹
            for x, y in path:
                connect_map[x][y] = 0

    # 연결 안 하고 넘어가는 경우도 포함
    dfs(cost, rest, connect_map)


for tc in range(1, T + 1):
    N = int(input())
    connect_map = [list(map(int, input().split())) for _ in range(N)]

    to_connect = []
    min_cost = float('inf')

    for i in range(N):
        for j in range(N):
            if connect_map[i][j] == 1 and not (i == 0 or j == 0 or i == N - 1 or j == N - 1):
                to_connect.append((i, j))

    dfs(0, to_connect, connect_map)
    print(f'#{tc} {min_cost}')
