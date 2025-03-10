import sys
from collections import deque

sys.stdin = open("input.txt")

T = int(input())

directions=[(1,0),(-1,0),(0,1),(0,-1)]

def search(flood_area):
    global max_safe_area
    temp_count = 0
    temp = deque()
    for i in range(N):
        for j in range(N):
            if flood_area[i][j]==True:
                temp.append((i,j))
                temp_count += 1
                flood_area[i][j] = False
            while temp:
                x,y = temp.popleft()
                for dx, dy in directions:
                    nx , ny = x+dx, y+dy 
                    if 0 <= nx < N and 0 <= ny < N and flood_area[nx][ny] == True:
                        flood_area[nx][ny]=False
                        temp.append((nx,ny))

    max_safe_area = max(max_safe_area, temp_count)

for tc in range(1, T + 1):
    N = int(input())

    safe_area = []  # N*N 행렬
    safe_num_list = set()  # 최종적으로 모든 숫자를 모아 저장하는 집합
    # flood_area=[[True]*N for _ in range(N)] # 침수 되었는지 확인하는 배열
    flood_area = [[True for _ in range(N)] for _ in range(N)]  # 침수 되었는지 확인하는 배열
    max_safe_area = 0   # 최대 안전 구역 갯수

    for _ in range(N):
        num_list = list(map(int, input().split()))
        safe_area.append(num_list)
        safe_num_list.update(set(num_list))

    for num in safe_num_list:
        flood_area = [[True for _ in range(N)] for _ in range(N)]
        for i in range(N):
            for j in range(N):
                if safe_area[i][j]-num <=0:
                    flood_area[i][j]=False

        search(flood_area)

    test = 0
    for i in range(N):
        for j in range(N):
            test += safe_area[i][j]

    if safe_area[0][0] * N * N == test:
        max_safe_area = 1
    print(max_safe_area)
