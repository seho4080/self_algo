from collections import deque
directions=[(1,0),(-1,0),(0,-1),(0,1)]
def bfs(start, end , visited):
    prev = [[[None]*2 for _ in range(len(map_data[0]))] for _ in range(len(map_data))]
    q = deque()
    q.append(start)
    while q:
        cx, cy, break_point = q.popleft()
        if (cx ,cy) == end :
            result = []
            bex = cx
            bey = cy
            while prev[bex][bey][break_point] is not None:
                temp = prev[bex][bey][break_point]
                bex, bey , break_point = temp 
                result.append(temp)
            result.reverse()
            return result[0]
        for dx, dy in directions:
            nx = cx+dx
            ny = cy + dy 
            if 0<=nx< len(map_data) and 0<=ny <len(map_data):
                if map_data[nx][ny]== 'G' and not visited[nx][ny][break_point]:
                    visited[nx][ny][break_point]= True
                    prev[nx][ny][break_point] = (cx,cy,break_point)
                    q.append((nx,ny,break_point))
                elif map_data[nx][ny]== 'T' and break_point==0 and not visited[nx][ny][1]:
                    visited[nx][ny][1]= True
                    q.append((nx,ny,break_point+1))
                    prev[nx][ny][1] = (cx,cy,break_point)
    return "U A"  # 도달 불가능 시 fallback