from collections import deque


directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]

def search_short_cut(start_point, start_map):
    global min_val
    q = deque()
    q.append(start_point)
    flag = True    
    while q:
        cx, cy, count, break_point= q.popleft()
        # print(cx, cy)
        if cx == N-1 and cy == M-1:
            min_val = min(min_val, count)
            return min_val
        for dx, dy in directions:
            nx = cx + dx
            ny = cy + dy
            # breakpoint가 1일 경우
            if 0<=nx<len(start_map) and 0<= ny <len(start_map[0]) and start_map[nx][ny]==0 and not visited[nx][ny][break_point]:
                # 이동횟수 증가
                # 다음 이동 추가
                q.append((nx,ny,count + 1,break_point))
                # 방문한 것 표시
                # visited[nx][ny] = True
                visited[nx][ny][break_point] = True

            # 한 번만 가능함
            # breakpoint가 0인 경우
            elif 0<= nx <len(start_map) and 0<= ny <len(start_map[0]) and break_point==0 and not visited[nx][ny][1]:
                # 이동횟수
                q.append((nx,ny,count + 1,break_point+1))
                # print("break됨")
                # 방문한 것 표시
                # visited[nx][ny] = True
                visited[nx][ny][1] = True
        
        print(visited)
        # print(q)
    # 못가는 경우
    return -1

# 도착 지점
N, M = map(int, input().split())

# 맵 
# start_map = [list(map(int, input().split())) for _ in range(N)]
start_map = [list(map(int, input().strip())) for _ in range(N)]
# for _ in range(N):
    # temp = list(input().strip())

visited = [[[False]*2 for _ in range(M)] for _ in range(N)]
visited[0][0][0] = True  # 시작점 방문 처리
# visited = [[False]*M for _ in range(N)]
# 벽 부순 횟수
break_point = 0

# 시작 지점 + 이동한 횟수 + 벽 부순 횟수
start_point = (0, 0, 1 , break_point)

min_val = 99999999
# print(len(start_map), len(start_map[0]))
# print(start_map[4][0])
min_val = search_short_cut(start_point, start_map)
print(min_val)
# print(start_map)
