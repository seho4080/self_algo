import sys
from collections import deque

sys.stdin = open("sample4_in.txt", "r")
input = sys.stdin.readline

directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

def find_min_cost(start):
    q = deque()
    q.append(start)
    while q:
        cx, cy = q.popleft()
        for dx, dy in directions:
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < N and 0 <= ny < N:
                if mt[cx][cy] > mt[nx][ny]:
                    cost = 0
                elif mt[cx][cy] == mt[nx][ny]:
                    cost = 1
                else:
                    cost = 2 * (mt[nx][ny] - mt[cx][cy])
                
                new_cost = min_cost[cx][cy] + cost
                if new_cost < min_cost[nx][ny]:
                    min_cost[nx][ny] = new_cost
                    q.append((nx, ny))

T = int(input())
for tc in range(1, T + 1):
    N = int(input())
    mt = [list(map(int, input().split())) for _ in range(N)]
    min_cost = [[float('inf')] * N for _ in range(N)]
    min_cost[0][0] = 0
    find_min_cost((0, 0))
    print(f'#{tc} {min_cost[N - 1][N - 1]}')
