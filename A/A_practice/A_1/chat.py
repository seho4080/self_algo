import sys
sys.stdin = open("A11.txt")  # or input() if using console
input = sys.stdin.readline

# 오른쪽, 아래, 왼쪽, 위
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

# 우회전만 가능 → (dir + 1) % 4
def rotate(direction):
    return (direction + 1) % 4

# 방향을 바꿔가며 사과에 도달하는 최소 회전 횟수
def min_turns_to_apple(start_x, start_y, start_dir, target_x, target_y):
    from collections import deque

    visited = [[[False] * 4 for _ in range(N)] for _ in range(N)]
    q = deque()
    q.append((start_x, start_y, start_dir, 0))
    visited[start_x][start_y][start_dir] = True

    while q:
        x, y, d, turns = q.popleft()

        # 도착
        if (x, y) == (target_x, target_y):
            return turns

        # 직진
        dx, dy = directions[d]
        nx, ny = x + dx, y + dy
        if 0 <= nx < N and 0 <= ny < N and not visited[nx][ny][d]:
            visited[nx][ny][d] = True
            q.appendleft((nx, ny, d, turns))  # 직진은 회전 없이 우선순위 높게

        # 우회전 후 전진
        nd = rotate(d)
        dx, dy = directions[nd]
        nx, ny = x + dx, y + dy
        if 0 <= nx < N and 0 <= ny < N and not visited[nx][ny][nd]:
            visited[nx][ny][nd] = True
            q.append((nx, ny, nd, turns + 1))  # 회전 + 전진

    return float('inf')  # 도달 못하는 경우는 없다고 보장되어 있음

# 테스트케이스 처리
T = int(input())
for tc in range(1, T + 1):
    N = int(input())
    board = [list(map(int, input().split())) for _ in range(N)]

    # 사과 정보 모으기 (번호, x, y)
    apples = []
    for i in range(N):
        for j in range(N):
            if board[i][j] != 0:
                apples.append((board[i][j], i, j))

    apples.sort()  # 번호 순 정렬

    # 시작 위치, 방향, 회전 횟수
    cx, cy = 0, 0
    direction = 0  # 오른쪽
    total_turns = 0

    for _, ax, ay in apples:
        turns = min_turns_to_apple(cx, cy, direction, ax, ay)
        total_turns += turns
        cx, cy = ax, ay

        # 방향도 업데이트 (회전 경로 따라 이동했기 때문에 추정)
        # 새 방향을 다시 계산해서 갱신
        dx, dy = ax - cx, ay - cy
        for i, (ddx, ddy) in enumerate(directions):
            if 0 <= cx + ddx < N and 0 <= cy + ddy < N and \
               cx + ddx == ax and cy + ddy == ay:
                direction = i
                break

    print(f"#{tc} {total_turns}")
