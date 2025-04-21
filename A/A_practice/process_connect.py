import sys
import copy

# input = sys.stdin.readline("sample.txt")
sys.stdin = open("sample_input.txt")

input = sys.stdin.readline

directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]

T = int(input())
T = 1

# DFS로 깊이 탐색을 진행해야 할 것 같아요
# 근데 BFS로 방향 탐색도 해야 할 것 같아요
# 완전 탐색이긴 한데 모든 경우를 다 봐야하니까
# x == 0 or y == 0 or x ==N-1 or y ==N-1 여기에 있는 거는 걍 연결되어 있는 거임 continue 해야함
def dfs(cost, to_connect, connect_map):
    global min_cost
    # temp_connect = connect_map[:]
    temp_connect = copy.deepcopy(connect_map)
    # 종료 조건
    if not to_connect:
        min_cost = min(min_cost, cost)
        return
    
    # cx, cy = to_connect.pop()
    cx, cy = to_connect[-1]
    for dx, dy in directions:
        flag = True
        # 이걸로 가장자리에 있는 것 커버
        if cx == 0 or cy == 0 or cx ==N-1 or cy ==N-1:
            continue
        # 1이 있나 확인
        temp_x = cx +dx
        temp_y = cy +dy
        while 0<= temp_x < N and 0<= temp_y < N:
            temp_x= temp_x+dx
            temp_y= temp_y+dy
            if temp_connect[temp_x][temp_y]==1:
                flag = False
                break
        # 1로 채우기
        temp_x = cx +dx
        temp_y = cy +dy
        while (0<= temp_x <= N-1 and 0<= temp_y <= N-1) and flag:
            temp_x= temp_x+dx
            temp_y= temp_y+dy
            temp_connect[temp_x][temp_y] = 1
            cost+=1
        dfs(cost, to_connect[:-1], temp_connect)
        # 백트래킹 부분
        to_connect.append((cx,cy))
        # temp_connect = connect_map[:]
        temp_connect = copy.deepcopy(connect_map)

    # 4방향 탐색인데, 비었는지 확인하고 진행해야함
    # 진행되었다면 (cost, to_connect)를 진행하면 될 것 같음 
    # for는 4방향 탐색만 하면 되지 않나 생각이 듬 어차피 


for tc in range(1,T+1):
    N = int(input())
    connect_map =[list(map(int, input().split())) for _ in range(N)]

    to_connect =[]
    min_cost = 9999999999
    for i in range(N):
        for j in range(N):
            if connect_map[i][j]==1:
                to_connect.append((i,j))
    print(connect_map)
    dfs(0, to_connect, connect_map)
    print(f'{tc} {min_cost}')

