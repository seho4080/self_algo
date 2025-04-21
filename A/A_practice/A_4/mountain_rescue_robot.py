import sys
from collections import deque

sys.stdin = open("sample4_in.txt", "r")  # input.txt 파일을 표준 입력처럼 사용
input = sys.stdin.readline          # 빠른 입력 처리

directions = [(0,1),(0,-1),(1,0),(-1, 0)]
def find_min_cost (start):
    q = deque()
    q.append(start)
    while q:
        cx,cy = q.popleft()
        # if (cx,cy) == (N-1, N-1):
            # return
        for dx,dy in directions:
            nx = cx+dx
            ny = cy+dy
            if 0<= nx < N and 0 <= ny < N :
                # 현재 높이가 다음 높이 보다 클때
                if mt[cx][cy]>mt[nx][ny]:
                    # if min_cost[nx][ny]> mt[cx][cy]:
                    if min_cost[nx][ny]<= min_cost[cx][cy]:
                        continue
                    else:
                        min_cost[nx][ny] = min_cost[cx][cy]
                        q.append((nx, ny))
                        print("cx>nx", min_cost)
                    # min_cost[nx][ny] = min_cost[cx][cy]
                    # q.append((nx, ny))
                    # print("cx>nx", min_cost)
                # 현재 높이와 다음 높이가 같을때
                elif mt[cx][cy]==mt[nx][ny]:
                    # if min_cost[nx][ny]> min_cost[cx][cy]+1:
                    #     min_cost[nx][ny] = min_cost[cx][cy] +1
                    #     print("same",min_cost)
                    #     q.append((nx, ny))
                    if min_cost[nx][ny]<= min_cost[cx][cy]+1:
                        print(min_cost[nx][ny])
                        print(min_cost[cx][cy]+1)
                        print(cx,cy)
                        print(nx,ny)
                        
                        continue
                    else:
                        min_cost[nx][ny] = min_cost[cx][cy] +1
                        print("same",min_cost)
                        q.append((nx, ny))
                # 현재 높이 보다 다음 높이가 클 때
                elif mt[cx][cy]<mt[nx][ny]:
                    # if min_cost[nx][ny]> min_cost[cx][cy] + (2* abs(mt[nx][ny]-mt[cx][cy])):
                    #     min_cost[nx][ny] = min_cost[cx][cy] + (2* abs(mt[nx][ny]-mt[cx][cy]))
                    #     print("nx>cx",min_cost)
                    #     q.append((nx, ny))
                    if min_cost[nx][ny] <= min_cost[cx][cy] + (2* abs(mt[nx][ny]-mt[cx][cy])):
                        continue
                    else:
                        min_cost[nx][ny] = min_cost[cx][cy] + (2* abs(mt[nx][ny]-mt[cx][cy]))
                        print("nx>cx",min_cost)
                        q.append((nx, ny))

        # print(min_cost)

T = int(input())
T = 2

for tc in range(1,T+1):
    N = int(input())
    mt = [list(map(int,input().split())) for _ in range(N)]
    min_cost = [[99999999]*N for _ in range(N)]
    min_cost[0][0] = 0
    find_min_cost((0,0))
    print(min_cost)
    # print(f'#{tc} {min_cost[N-1][N-1]}')