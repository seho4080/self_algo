# 0~N개까지 베는 경우를 다 찾아 볼 수 있지 않나요?
# 조합으로 찾아서 베고 visited로 확인하면서 최단거리를 정하는거지 필드크기는 최대 10*10 에 K는 최대 5까지니까
# min 정해 놓고 넘으면 out하는 backtracking도 넣으면 완 ㅋ 벽
# (최단 거리가 아닌, 최소 리모컨 조작 횟수임에 유의하라.) 아 최소 리모컨이네
# 'G' : RC카가 이동 가능한 땅
# 'T' : RC카가 이동이 불가능한 나무
# 'X' : 현재 RC카의 위치
# 'Y' : RC카를 이동 시키고자 하는 위치
# 최소회전 + 최단거리
# 값을 확인하면서 갈까?
# start, end 값은 정해져 있으니까
import sys
sys.stdin = open("sample_input.txt")

from itertools import combinations

# x-> y까지 갈 횟수
from collections import deque
from itertools import combinations


# 방향: 북동남서 (시계방향)
dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]

def bfs(grid, start, end):
    N = len(grid)
    visited = [[[False]*4 for _ in range(N)] for _ in range(N)]
    q = deque()

    # 시작 방향은 북쪽(0) 고정
    q.append((start[0], start[1], 0, 0))  # x, y, 방향(북), 조작 수 0
    visited[start[0]][start[1]][0] = True

    while q:
        x, y, d, count = q.popleft()
        if (x, y) == end:
            return count

        # 1. 전진
        dx, dy = dirs[d]
        nx, ny = x + dx, y + dy
        if 0 <= nx < N and 0 <= ny < N and grid[nx][ny] != 'T':
            if not visited[nx][ny][d]:
                visited[nx][ny][d] = True
                q.append((nx, ny, d, count + 1))

        # 2. 좌/우 회전 (조작 수 +1)
        for nd in [(d - 1) % 4, (d + 1) % 4]:
            if not visited[x][y][nd]:
                visited[x][y][nd] = True
                q.append((x, y, nd, count + 1))

    return -1  # 도달 불가


T = int(input())
for tc in range(1, T + 1):
    N, K = map(int, input().split())
    rc_map = [list(input().strip()) for _ in range(N)]
    # 나무 들어 갈 곳
    trees = []
    # 전체 맵 탐색하면서 시작, 종료, 나무 뽑기
    for i in range(N):
        for j in range(N):
            if rc_map[i][j] == 'X':
                start = (i, j)
            elif rc_map[i][j] == 'Y':
                end = (i, j)
            elif rc_map[i][j] == 'T':
                trees.append((i, j))

    min_moves = 9999999
    found = False

    # 0~K개 나무 베기 조합
    for k in range(K + 1):
        for cut_trees in combinations(trees, k):
            new_map = [row[:] for row in rc_map]
            # 잘린 나무 업데이트
            for x, y in cut_trees:
                new_map[x][y] = 'G'
            # 나무 잘랐는데 도착지점 까지 못가는 경우 미리 컷
            stack = [start]
            visited_tmp = [[False] * N for _ in range(N)]
            visited_tmp[start[0]][start[1]] = True
            reachable = False

            while stack:
                x, y = stack.pop()
                if (x, y) == end:
                    reachable = True
                    break
                for dx, dy in dirs:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < N and 0 <= ny < N and new_map[nx][ny] != 'T' and not visited_tmp[nx][ny]:
                        visited_tmp[nx][ny] = True
                        stack.append((nx, ny))

            if not reachable:
                continue  # 도달 불가능

            # 가능하면 횟수 셈
            moves = bfs(new_map, start, end)
            if moves != -1:
                found = True
                min_moves = min(min_moves, moves)

    print(f"#{tc} {min_moves}")
