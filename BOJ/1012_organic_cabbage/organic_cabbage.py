from collections import deque

T = int(input())

directions= [(1, 0), (-1, 0), (0, -1), (0, 1)]

def connect(start, farm ,visited):
    global count
    q = deque()
    q.append(start)
    while q:
        cx, cy = q.popleft()
        for dx, dy in directions:
            nx = cx+dx
            ny = cy+dy
            if 0<= nx <N and 0<= ny <M and not visited[nx][ny] and farm[nx][ny]==1:
                q.append((nx,ny))
                visited[nx][ny] = True
    count+=1

for _ in range(1,T+1):
    M,N,K = map(int, input().split())
    cabbages = [tuple(map(int, input().split())) for _ in range(K)]
    farm = [ [0] *M  for _ in range(N) ]
    for x,y in cabbages:
        farm[y][x]=1
    visited= [ [False] *M  for _ in range(N) ]
    count = 0
    for i in range(N):
        for j in range(M):
            if farm[i][j]==1 and visited[i][j]==False:
                visited[i][j]=True
                start = (i,j)
                connect(start, farm, visited )
    
    print(count)