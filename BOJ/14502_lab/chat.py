import sys
from collections import deque
from itertools import combinations  # 조합 사용

sys.stdin = open("sample1.txt")

T = int(input())

# 방향 벡터 (상, 하, 좌, 우)
directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]


# 2. 바이러스 퍼트리기 (BFS)
def spread_virus(lab, virus_start):
    global count

    queue = deque(virus_start)
    temp_lab = [row[:] for row in lab]  # 원본 유지

    while queue:
        row, col = queue.popleft()
        for dx, dy in directions:
            nrow, ncol = row + dx, col + dy
            if 0 <= nrow < N and 0 <= ncol < M and temp_lab[nrow][ncol] == 0:
                count += 1
                temp_lab[nrow][ncol] = 2  # 바이러스 확산
                queue.append((nrow, ncol))

    # 안전 영역 개수 카운트
    return sum(row.count(0) for row in temp_lab)


# 1. 벽 세우기 + 2. 바이러스 퍼트리기 + 3. 안전 영역 계산
def max_safe_area():
    max_area = 0

    # 3개의 벽을 세울 모든 조합 확인
    for walls in combinations(can_build, 3):
        temp_lab = [row[:] for row in lab]  # 원본 유지

        # 벽 세우기
        for x, y in walls:
            temp_lab[x][y] = 1

        # 바이러스 확산 후 안전 영역 계산
        safe_area = spread_virus(temp_lab, virus_start)
        max_area = max(max_area, safe_area)

    return max_area


# 테스트 케이스 실행
for _ in range(T):
    N, M = map(int, input().split())
    lab = [list(map(int, input().split())) for _ in range(N)]
    count =0
    can_build = []  # 벽을 세울 수 있는 위치 (0인 곳)
    virus_start = []  # 바이러스 시작 위치 (2인 곳)

    for i in range(N):
        for j in range(M):
            if lab[i][j] == 0:
                can_build.append((i, j))
            elif lab[i][j] == 2:
                virus_start.append((i, j))

    # 최대 안전 영역 계산
    result = max_safe_area()
    print(count)
    print(result)
