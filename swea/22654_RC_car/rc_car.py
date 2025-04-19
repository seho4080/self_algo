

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
            if rc_map[i][j] == "X":
                start = (i, j)
            if rc_map[i][j] == "Y":
                end_point = (i, j)

    Q = int(input())
    where_to_go = []
    for _ in range(Q):
        num, order = map(str, input().split())
        where_to_go.append(order)
    # 가야할 방향
    direction = 0
    # 출발 위치
    x, y = start
    # 도착여부 파악
    results= []

    for go in where_to_go:
        for step in go:
            # 앞으로 가라는거임
            if step == "A":
                dx, dy = directions[direction]
                nx = dx + x
                ny = dy + y
            # nx, ny가 벽 일 때 아무것도 안함
            if 0 <= nx < N and 0 <= ny < N and rc_map[nx][ny] != "T":
                x, y = nx, ny

            # 우회전하라는 거임
            if step == "R":
                direction += 1
                direction %= 4

            # 좌회전 하라는 거임
            if step == "L":
                direction -= 1
                if direction < 0:
                    direction = 3
                direction %= 4


        if x == end_point[0] and y == end_point[1]:
            results.append(1)
        else:
            results.append(0)




    print(f'{tc} ')