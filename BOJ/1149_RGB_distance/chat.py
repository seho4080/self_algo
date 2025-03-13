N = 3
RGB = [[10, 20, 30], [20, 30, 10], [30, 10, 20]]

visited = [[True] * 3 for _ in range(N)]
temp_min = float("inf")


def dfs(depth, total, prev_color):
    global temp_min

    # 종료 조건: 모든 줄을 선택했을 때
    if depth == N:
        temp_min = min(temp_min, total)
        return

    for color in range(3):
        # 이전 색상과 같은 색상은 선택하지 않음
        if color == prev_color:
            continue

        # 현재 색상 선택
        dfs(depth + 1, total + RGB[depth][color], color)


# DFS 시작 (prev_color = -1로 시작해 첫 색상에 제한을 두지 않음)
dfs(0, 0, -1)

print("최소값:", temp_min)

# ==============================================================


N = 3
RGB = [[10, 20, 30], [20, 30, 10], [30, 10, 20]]

visited = [[True] * 3 for _ in range(N)]
temp_min = float("inf")


def backtrack(depth, total, prev_color):
    global temp_min

    # 가지치기 (이미 최소값보다 크면 종료)
    if total >= temp_min:
        return

    # 종료 조건
    if depth == N:
        temp_min = min(temp_min, total)
        return

    for color in range(3):
        if color != prev_color:
            visited[depth][color] = False  # 방문 처리
            backtrack(depth + 1, total + RGB[depth][color], color)
            visited[depth][color] = True  # 방문 해제 (백트래킹)


backtrack(0, 0, -1)

print("최소값:", temp_min)
