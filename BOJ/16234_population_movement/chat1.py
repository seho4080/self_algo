from collections import deque
import copy

directions = [(1,0), (-1,0), (0,1), (0,-1)]

def bfs(start_val, cx, cy):
    q = deque()
    q.append((cx, cy))
    visited[cx][cy] = True
    temp_sum = start_val
    temp_index = [(cx, cy)]
    count = 1

    while q:
        cx, cy = q.popleft()
        for dx, dy in directions:
            nx = cx + dx
            ny = cy + dy
            # 조건 확인하고 국경열지 확인함
            # nx, ny 범위 조건 , 국경개방 조건 L < X <R, 방문했는지 여부 visited
            if 0 <= nx < N and 0 <= ny < N and not visited[nx][ny]:
                if L <= abs(country_list[cx][cy] - country_list[nx][ny]) <= R:
                    q.append((nx, ny))
                    visited[nx][ny] = True
                    temp_sum += country_list[nx][ny]
                    count += 1
                    temp_index.append((nx, ny))
    
    temp_population = temp_sum // count
    for x, y in temp_index:
        country_list[x][y] = temp_population

    return count > 1  # 이동이 일어난 경우만 True
        

N, L, R = map(int, input().split())
country_list = [list(map(int, input().split())) for _ in range(N)]

# BFS 탐색으로 풀기 
# 그냥 처음에 조건 부합하면 q에 넣고 다음거 확인하고 그런식으로 계속 더함 
# 그리고 N으로 나눠서 여태까지 넣어놨던 곳 인덱스에 최신화 
# visited로 F -> T로 바꿔서 봤던 곳 다시는 탐색 안하게 처리 
# while로 처리해서 인구 이동 전이랑 후랑 같으면 그만하고 값 출력 
day = 0
while True:
    visited = [[False] * N for _ in range(N)]
    a = copy.deepcopy(country_list)
    move = False  # 이동 여부 체크
    for i in range(N):
        for j in range(N):
            if not visited[i][j]:
                moved = bfs(country_list[i][j], i, j)
                if moved:
                    move = True

    if not move:
        break
    else:
        day += 1

print(day)
