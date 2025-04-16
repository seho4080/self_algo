from collections import deque
import copy

directions = [(1,0), (-1,0), (0,1), (0,-1)]

def bfs (q, count):

    while q:
        x, cx, cy = q.popleft()
        print(x)
        temp_sum = x
        temp_index =[(cx,cy)]    
        for dx, dy in directions:
            nx = cx+dx
            ny = cy+dy
            # 조건 확인하고 국경열지 확인함
            # nx, ny 범위 조건 , 국경개방 조건 L < X <R, 방문했는지 여부 visited
            if 0<=nx<N and 0<=ny<N and L <= x- country_list[nx][ny] <= R and not visited[nx][ny]:
                q.append((country_list[nx][ny], nx, ny))
                # 방문 표시
                visited[nx][ny]=True
                # 나라 국민 총합
                temp_sum += country_list[nx][ny]
                # 나라 갯수
                count+=1
                # 방문한 인덱스 저장을 해야함
                temp_index.append((nx,ny))
    
    temp_population = temp_sum//count
    print(temp_sum, count)
    print("temp", temp_population)
    for x, y in temp_index:
        country_list[x][y] = temp_population

    return

N, L, R = map(int, input().split())



country_list = [list(map(int, input().split())) for _ in range(N)]
visited = [[False]*N for _ in range(N)]

# BFS 탐색으로 풀기 
# 그냥 처음에 조건 부합하면 q에 넣고 다음거 확인하고 그런식으로 계속 더함 
# 그리고 N으로 나눠서 여태까지 넣어놨던 곳 인덱스에 최신화 
# visited로 F -> T로 바꿔서 봤던 곳 다시는 탐색 안하게 처리 
# while로 처리해서 인구 이동 전이랑 후랑 같으면 그만하고 값 출력 
q = deque()
day = 0
while True:
    a = copy.deepcopy(country_list)
    for i in range(N):
        for j in range(N):
            if not visited[i][j]:
                visited[i][j] = not visited[i][j]
                q.append((country_list[i][j], i, j))
                bfs(q,1)
                # print(country_list)


    if a == country_list:
      break
    else:
      day+=1


print(day)

