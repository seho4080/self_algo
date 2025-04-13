T = int(input())

# 북 동 남 서 (시계방향)
directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]

for tc in range(1, T+1):
    N = int(input())
    rc_map = [list(input().strip()) for _ in range(N)]

    # 시작점, 도착점 찾기
    for i in range(N):
        for j in range(N):
            if rc_map[i][j] == 'X':
                start = (i, j)
            elif rc_map[i][j] == 'Y':
                end = (i, j)

    Q = int(input())
    results = []

    for _ in range(Q):
        C, *commands = input().split()
        commands = commands[0]  # 커맨드 문자열만 받음

        x, y = start
        direction = 0  # 항상 위쪽을 바라보는 방향부터 시작 (북쪽)

        for cmd in commands:
            if cmd == 'A':
                dx, dy = directions[direction]
                nx, ny = x + dx, y + dy

                if 0 <= nx < N and 0 <= ny < N and rc_map[nx][ny] != 'T':
                    x, y = nx, ny
            elif cmd == 'L':
                direction = (direction - 1) % 4
            elif cmd == 'R':
                direction = (direction + 1) % 4

        if (x, y) == end:
            results.append("1")
        else:
            results.append("0")

    print(f"#%d %s" % (tc, ' '.join(results)))
