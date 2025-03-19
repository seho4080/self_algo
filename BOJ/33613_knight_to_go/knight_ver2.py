# 8방향으로 갈 수 있음 
# 2번 실행되는거를 한번으로 처리 
# DFS로 처리 
# visited만들어서 2번 연속 False면 return 

# import sys
# sys.stdin = open("input.txt")
import copy
from collections import deque

directions =[(-2, -1),(-2, 1),(2, 1),(2, -1),(1, -2),(1, 2),(-1, -2),(-1, 2)]


#  언제 방문지를 확인해야 할까 ?
# 1일 때는 도착해도 되지 않음 ?
#  count가 2일때 어떻게 해야하는거 아님?

# 두 번 이동했을 때 count 초기화 및 시작 지점 넣기 visited 변경

N = int(input())

R,C = map(int,input().split())

visited = [[True]*(N+1) for _ in range(N+1)]
visited[R][C]=False
# 시작 지점 넣기
stack = deque()
stack.append((R,C))
# 홀수 부터 시작
count = 1

check_list = []



while True:
    # 두 번째 위치 모음집 일 경우

    # print("stack", stack)
    # temp_visited= visited.copy()  

    if count%2==0:
        temp_visited = copy.deepcopy(visited)
        i =len(stack)
        temp=0
        while temp<i:
            temp+=1
            x, y = stack.popleft()
            for dx ,dy in directions:
                nx = dx + x
                ny = dy + y
                # print('count=2',nx,ny)
                if 1<= nx <=N and 1<= ny <=N and visited[nx][ny] :
                    # print('들어가라')
                    stack.append([nx,ny])
                    check_list.append((nx,ny))
            # print(check_list)
        # 위치 바꿈
        # print("위치바꿔유")
        for x, y in check_list:
            visited[x][y] = False
        if temp_visited == visited:
            break
    else:
        # 첫 번째 위치모음집 일 경우
        # print("안들어오게?")
        i =len(stack)
        temp=0
        while temp<i:
            temp+=1
            x, y = stack.popleft()
            for dx ,dy in directions:
                nx = dx + x
                ny = dy + y
                # print(nx,ny)
                if 1<= nx <=N and 1<= ny <=N:
                    stack.append([nx,ny])

    count+=1

# print(visited)
total_knight=0
for i in range(len(visited)):
    for j in range(len(visited)):
        if visited[i][j]==False:
            total_knight+=1
print(total_knight)

