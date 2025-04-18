import sys
from collections import deque

input = sys.stdin()

T = int(input())


directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]
def search_end(start, end, visited):
    global r_cost
    q = deque()
    q.append(start)
    while q:
        cx, cy, cost = q.popleft()
        if (cx,cy) == end:
            r_cost = min(r_cost, cost)
            return 
        for dx, dy in directions:
            nx = cx + dx
            ny = cy + dy
            if 0<= nx < len(visited) and 0 <= ny < len(visited) and not visited[nx][ny]:
                q.append((nx,ny,cost +supply_map[nx][ny]))
                visited[nx][ny] = True

    return
for tc in range(1,T+1):
    N = int(input())
    supply_map=[list(map(int, input().strip())) for _ in range(N)]
    visited = [ [[False]*N] for _ in range(N) ]
    visited[0][0] = True
    r_cost = 999999999
    search_end( (0, 0 ,0), (N-1,N-1), visited)