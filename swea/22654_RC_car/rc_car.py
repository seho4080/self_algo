

T = int(input())

directions = {
    0 : (1, 0),
    1 : (0, -1),
    2 : (-1,0),
    3 : (0,1)
}

for tc in range(1, T+1):
    N = int(input())
    rc_map = [list(map(str, input().split())) for _ in range(N)]
    start = 0
    end_point = 0

    for i in range(N):
        for j in range(N):
            if rc_map[i][j]=="X":
                start = (i,j)
            if rc_map[i][j] == "Y":
                end_point = (i, j)

    Q = int(input())
    where_to_go = []
    for _ in range(Q):
        num, order = map(str, input().split())
        where_to_go.append(order)
    # 가야할 방향
    direction = 0


    if order[0].pop == "A":
        dx, dy = directions[direction]
    # nx, ny가 벽 일 때 아무것도 안함
    if rc_map[nx][ny]=="T":
        nx, ny -= dx,dy


    if order[0].pop == "R":
        direction += 1
        direction %= 4
    if order[0].pop == "L":
        direction -= 1
        if direction < 0:
            direction = 3
        direction %= 4








    print(f'{tc} ')