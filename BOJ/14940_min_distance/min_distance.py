from collections import deque

N, M = map(int, input().split())


directions =[(1, 0), (-1, 0), (0, -1), (0, 1)]
def find_distance(start):
    q = deque()
    q.append(start)
    while q:
        cx, cy = q.popleft()
        for dx, dy in directions:
            nx = cx + dx
            ny = cy + dy
            if 0<= nx < N and 0<=ny < M and not visited[nx][ny] and start_map[nx][ny]==1 :
                cost[nx][ny] = cost[cx][cy]+1
                visited[nx][ny] = True
                q.append((nx,ny))
    


start_map = []


for _ in range(N):
    start_map.append(list(map(int, input().split())))
cost = [[0]*M for _ in range(N)]
visited=[[False]*M for _ in range(N)]

# 시작 점 찾기
for i in range(N):
    for j in range(M):
        if start_map[i][j]==2:
            start = (i,j)
            cost[i][j]=0
            visited[i][j] = True
            find_distance(start)
        elif start_map[i][j]==0:
            visited[i][j] = True

# print(visited)
# print(cost)
for i in range(N):
    for j in range(M):
        if not visited[i][j]:
            cost[i][j]= -1

for i in range(N):
    print(" ".join(map(str, cost[i])))