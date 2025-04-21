M, N, H = map(int, input().split())

directions =[(-1, 0, 0), (1, 0, 0), (0, -1, 0), (0, 1, 0), (0, 0, 1), (0, 0, -1)]
def ripe_tomato(start):
    cx,cy,cz = start
    for dx, dy, dz in directions:
        nx = cx+dx
        ny = cy+dy
        nz = cz+dz
        if 0<= nx < N and 0<= ny < M and 0<= nz < H and tomato_map[nx][ny][nz]==0:
            tomato_map[nx][ny][nz] = 1

tomato_map =[ list(map(int, input().split())) for _ in range(N)]

day = 0

#  한 번 다 돌고 day+1
for z in range(H):
    for x in range(N):
        for y in range(M):
            ripe_tomato((y,x,z))
day += 1

# 안익은 것을 찾는 방법 




print(day)