import sys
import copy

# 테스트용 파일 입력
sys.stdin = open("sample_input.txt")
input = sys.stdin.readline

# 방향: 하, 상, 좌, 우
directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]


def dfs(idx, connected, cost, connect_map):
    global max_core, min_cost

    # 모든 코어를 탐색한 경우
    if idx == len(to_connect):
        if connected > max_core:
            max_core = connected
            min_cost = cost
        elif connected == max_core:
            min_cost = min(min_cost, cost)
        return

    cx, cy = to_connect[idx]

    extended = False  # 이 코어를 연결한 경우만 True

    for dx, dy in directions:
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

        if not path:
            continue

        # 선 연결
        for x, y in path:
            connect_map[x][y] = 1

        dfs(idx + 1, connected + 1, cost + len(path), connect_map)

        # 백트래킹
        for x, y in path:
            connect_map[x][y] = 0

        extended = True

    # 연결 안 하고 넘기는 경우도 고려
    dfs(idx + 1, connected, cost, connect_map)


# 테스트 케이스 개수
T = int(input())
for tc in range(1, T + 1):
    N = int(input())
    connect_map = [list(map(int, input().split())) for _ in range(N)]

    to_connect = []
    max_core = 0
    min_cost = float('inf')

    for i in range(N):
        for j in range(N):
            if connect_map[i][j] == 1 and not (i == 0 or j == 0 or i == N-1 or j == N-1):
                to_connect.append((i, j))

    dfs(0, 0, 0, connect_map)
    print(f'#{tc} {min_cost}')
