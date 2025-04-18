from collections import deque

# 방향: 하, 상, 좌, 우
directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]

def bfs(start_x, start_y, graph):
    N, M = len(graph), len(graph[0])
    visited = [[[False] * 2 for _ in range(M)] for _ in range(N)]
    visited[start_x][start_y][0] = True  # 벽 안 부수고 시작점 방문

    q = deque()
    q.append((start_x, start_y, 1, 0))  # x, y, 거리, 벽 부순 횟수

    while q:
        x, y, dist, broken = q.popleft()

        if x == N - 1 and y == M - 1:
            return dist  # 최단 거리이므로 바로 반환

        for dx, dy in directions:
            nx, ny = x + dx, y + dy

            if 0 <= nx < N and 0 <= ny < M:
                # 벽이 아니고, 아직 방문 안 했을 때
                if graph[nx][ny] == 0 and not visited[nx][ny][broken]:
                    visited[nx][ny][broken] = True
                    q.append((nx, ny, dist + 1, broken))
                # 벽인데 아직 안 부쉈을 때
                elif graph[nx][ny] == 1 and broken == 0 and not visited[nx][ny][1]:
                    visited[nx][ny][1] = True
                    q.append((nx, ny, dist + 1, 1))

    return -1  # 끝까지 못 감a

N, M = map(int, input().split())
graph = [list(map(int, input().strip())) for _ in range(N)]
print(bfs(0, 0, graph))