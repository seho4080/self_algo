from collections import deque
from itertools import combinations

# 방향: 북 동 남 서
dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]

T = int(input())
for tc in range(1, T + 1):
    N, K = map(int, input().split())
    grid = [list(input().strip()) for _ in range(N)]

    # 시작, 끝, 나무 위치 추출
    trees = []
    for i in range(N):
        for j in range(N):
            if grid[i][j] == 'X':
                start = (i, j)
            elif grid[i][j] == 'Y':
                end = (i, j)
            elif grid[i][j] == 'T':
                trees.append((i, j))

    min_moves = float('inf')
    found = False

    # 나무 자르기 조합 시도
    for k in range(K + 1):
        for cut_trees in combinations(trees, k):
            # 지도 복사 + 나무 자르기
            new_map = [row[:] for row in grid]
            for x, y in cut_trees:
                new_map[x][y] = 'G'

            # 연결성 판단 (DFS)
            stack = [start]
            visited = [[False]*N for _ in range(N)]
            visited[start[0]][start[1]] = True
            reachable = False
            while stack:
                x, y = stack.pop()
                if (x, y) == end:
                    reachable = True
                    break
                for dx, dy in dirs:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < N and 0 <= ny < N and new_map[nx][ny] != 'T' and not visited[nx][ny]:
                        visited[nx][ny] = True
                        stack.append((nx, ny))

            if not reachable:
                continue  # 연결 안 되면 스킵

            # bfs
            q = deque()
            dist = {}  # key: (x, y, 방향) → 조작 횟수

            sx, sy = start
            q.append((sx, sy))
            dist[(sx, sy, 0)] = 0  # 북쪽(0) 시작

            while q:
                x, y = q.popleft()
                for d in range(4):
                    key = (x, y, d)
                    if key not in dist:
                        continue
                    count = dist[key]

                    # 전진
                    dx, dy = dirs[d]
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < N and 0 <= ny < N and new_map[nx][ny] != 'T':
                        nkey = (nx, ny, d)
                        if nkey not in dist or dist[nkey] > count + 1:
                            dist[nkey] = count + 1
                            q.append((nx, ny))

                    # 좌우 회전
                    for nd in [(d - 1) % 4, (d + 1) % 4]:
                        rkey = (x, y, nd)
                        if rkey not in dist or dist[rkey] > count + 1:
                            dist[rkey] = count + 1
                            q.append((x, y))

            # 도착점에서 4방향 중 최소 조작 수 구함
            res = min([dist[(end[0], end[1], d)] for d in range(4) if (end[0], end[1], d) in dist], default=-1)
            if res != -1:
                found = True
                min_moves = min(min_moves, res)

    print(f"#{tc} {min_moves}")
