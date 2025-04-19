from collections import deque

# 방향: 하, 상, 좌, 우
directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]

def bfs(start_x, start_y, graph):
    N, M = len(graph), len(graph[0])
    visited = [[[False] * 2 for _ in range(M)] for _ in range(N)]
    visited[start_x][start_y][0] = True

    # 이전 좌표 저장용: prev[x][y][벽 부숨 여부] = (px, py, pb)
    prev = [[[-1] * 2 for _ in range(M)] for _ in range(N)]

    q = deque()
    q.append((start_x, start_y, 1, 0))  # x, y, 거리, 벽 부순 여부

    while q:
        x, y, dist, broken = q.popleft()

        # 도착 시 경로 추적 후 출력
        if x == N - 1 and y == M - 1:
            path = []
            cur_x, cur_y, cur_broken = x, y, broken
            while (cur_x, cur_y) != (start_x, start_y):
                path.append((cur_x, cur_y))
                cur_x, cur_y, cur_broken = prev[cur_x][cur_y][cur_broken]
            path.append((start_x, start_y))
            path.reverse()

            print("최단경로:")
            for px, py in path:
                print(f"({px}, {py})", end=" ")
            print()
            return dist

        for dx, dy in directions:
            nx, ny = x + dx, y + dy

            if 0 <= nx < N and 0 <= ny < M:
                # 1. 벽이 아니고 방문 안 했을 때
                if graph[nx][ny] == 0 and not visited[nx][ny][broken]:
                    visited[nx][ny][broken] = True
                    prev[nx][ny][broken] = (x, y, broken)
                    q.append((nx, ny, dist + 1, broken))

                # 2. 벽이고 아직 부순 적 없으면
                elif graph[nx][ny] == 1 and broken == 0 and not visited[nx][ny][1]:
                    visited[nx][ny][1] = True
                    prev[nx][ny][1] = (x, y, broken)
                    q.append((nx, ny, dist + 1, 1))

    return -1  # 도착 못함

# 입력 처리
N, M = map(int, input().split())
graph = [list(map(int, input().strip())) for _ in range(N)]

# 실행
shortest_distance = bfs(0, 0, graph)
print(f"최단거리: {shortest_distance}")
