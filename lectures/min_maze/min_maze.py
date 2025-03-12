from collections import deque

dx = [1,-1,0,0]
dy = [0,0,1,-1]

# 재귀가 언제 끝나지?

def FIND_MAZE(queue, MAZE, result):
    result +=1 
    current_x, current_y = queue.popleft()
    if current_x==N-1 and current_y == M-1 :
        
        return result
    
    for i in range(4):
        next_x = current_x + dx[i]
        next_y = current_y + dy[i]
        if maze[next_x][next_y] == 1:
            queue.append([next_x,next_y])

    if 0<= current_x <= M-1 and 0<= current_y <= N-1:
        maze[current_x][current_y]=0
        FIND_MAZE(queue,maze,result)


N, M = int(map, input().split())

# 이중리스트로 미로 만들기 
maze =[]
# 도착지까지 최소로 간것은 몇 번만에 갔나?
count = 0

for i in range(N):
     maze.append(list(map,input().split()))

to_go_queue = deque()
to_go_queue.append([0, 0])
FIND_MAZE(to_go_queue, maze, count)