from collections import deque
import copy

directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

def bfs(x, y):
    q = deque()
    q.append((x, y))
    temp_index = [(x, y)]
    temp_sum = country_list[x][y]
    visited[x][y] = True
    count = 1

    while q:
        cx, cy = q.popleft()
        for dx, dy in directions:
            nx = cx + dx
            ny = cy + dy
            if 0 <= nx < N and 0 <= ny < N and not visited[nx][ny]:
                # 음수처리
                if L <= abs(country_list[cx][cy] - country_list[nx][ny]) <= R:
                    q.append((nx, ny))
                    visited[nx][ny] = True
                    temp_sum += country_list[nx][ny]
                    count += 1
                    temp_index.append((nx, ny))

    if count > 1:
        temp_population = temp_sum // count
        for x, y in temp_index:
            country_list[x][y] = temp_population
        return True  # 인구 이동 발생
    return False  # 없음

# BFS 탐색으로 풀기 
# 그냥 처음에 조건 부합하면 q에 넣고 다음거 확인하고 그런식으로 계속 더함 
# 그리고 N으로 나눠서 여태까지 넣어놨던 곳 인덱스에 최신화 
# visited로 F -> T로 바꿔서 봤던 곳 다시는 탐색 안하게 처리 
# while로 처리해서 moved로 T/F처리
N, L, R = map(int, input().split())
country_list = [list(map(int, input().split())) for _ in range(N)]

day = 0
while True:
    visited = [[False] * N for _ in range(N)]
    moved = False

    for i in range(N):
        for j in range(N):
            if not visited[i][j]:
                if bfs(i, j):
                    moved = True

    if not moved:
        break
    day += 1

print(day)
