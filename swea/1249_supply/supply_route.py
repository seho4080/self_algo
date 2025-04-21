import sys
from collections import deque

sys.stdin = open("input.txt", "r")  # input.txt 파일을 표준 입력처럼 사용
input = sys.stdin.readline          # 빠른 입력 처리

T = int(input())


directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]
def search_end(start, end, visited):
    q = deque()
    q.append(start)
    while q:
        cx, cy= q.popleft()
        for dx, dy in directions:
            nx = cx + dx
            ny = cy + dy
            if 0<= nx < len(visited) and 0 <= ny < len(visited) and visited[nx][ny] > visited[cx][cy]+supply_map[nx][ny]:
                visited[nx][ny] = visited[cx][cy]+supply_map[nx][ny]
                q.append((nx,ny))
                # print(visited)
                

    return
for tc in range(1,T+1):
    N = int(input())
    supply_map=[list(map(int, input().strip())) for _ in range(N)]
    visited = [ [999999999]*N for _ in range(N) ]
    visited[0][0] = supply_map[0][0]
    # print(supply_map)
    # print(visited)

    # print("시작")
    search_end( (0, 0), (N-1,N-1), visited)
    print(f'#{tc} {visited[N-1][N-1]}')