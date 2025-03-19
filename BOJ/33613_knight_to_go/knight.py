# 8방향으로 갈 수 있음 
# 2번 실행되는거를 한번으로 처리 
# DFS로 처리 
# visited만들어서 2번 연속 False면 return 

import sys
sys.stdin = open("input.txt")


directions =[(-2, -1),(-2, 1),(2, 1),(2, -1),(-2, 1),(-2, -1),(2, 1),(2, -1)]


# 그러면, 인자로 뭘 받아야함?
def dfs (visited, stack, count):
    
    sx, sy = stack.pop()

    # 8방향 탐색
    for y,x in directions:
        nx = sx + x
        ny = sy + y
        if count<2:
            if 1<nx<=N and 1<ny<=N :
                stack.append((nx,ny))
        else:
            # 두 번째 일때 visited를 바꿔주고 count를 ? 어케함? 
            if 1<nx<=N and 1<ny<=N :
                stack.append((nx, ny))
            visited[sx][sy] = False    
    # 재귀 호출 하면서..?
    dfs(visited, stack, count)

    # 언제 방문지를 확인해야 할까 ?
    # 1일 때는 도착해도 되지 않음 ?
    # count가 2일때 어떻게 해야하는거 아님?

    # 두 번 이동했을 때 count 초기화 및 시작 지점 넣기 visited 변경
    if count == 2 and visited:
        stack.append((i,j))
        visited[x][y] = False


N = int(input())

R,C = map(int,input().split())

visited = [[True]*(N+1) for _ in range(N+1)]
# 시작 지점 넣기
    
stack=[(R,C)]
dfs(visited,stack,0)

