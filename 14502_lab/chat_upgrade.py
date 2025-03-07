import sys
from collections import deque

sys.stdin = open("sample1.txt")

T = int(input())

# 방향 벡터 (상, 하, 좌, 우)
directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]


# 2. 바이러스 퍼트리기 (BFS) - 최적화된 버전
def spread_virus(temp_lab, virus_start, empty_count):
    global count
    # count+=1
    queue = deque(virus_start)
    infected_count = 0  # 감염된 공간 수

    while queue:
        row, col = queue.popleft()
        for dx, dy in directions:
            nrow, ncol = row + dx, col + dy
            if 0 <= nrow < N and 0 <= ncol < M and temp_lab[nrow][ncol] == 0:
                count += 1
                temp_lab[nrow][ncol] = 2  # 바이러스 확산
                queue.append((nrow, ncol))
                infected_count += 1

                # 남은 안전 공간이 없으면 조기 종료
                if infected_count == empty_count:
                    return 0

    return empty_count - infected_count  # 남은 안전 공간 수 반환


# 1. 벽 세우기 최적화 + 2. 바이러스 퍼트리기
def build_walls(idx, selected, empty_count):
    global max_area

    # 벽이 3개 세워졌다면, 바이러스 확산 후 안전 영역 계산
    if len(selected) == 3:
        temp_lab = [row[:] for row in lab]  # 원본 유지
        for x, y in selected:
            temp_lab[x][y] = 1  # 벽 세우기

        # 바이러스 확산 후 안전 영역 계산
        safe_area = spread_virus(
            temp_lab, virus_start, empty_count - 3
        )  # 벽 3개 제외한 빈 공간만 전달
        max_area = max(max_area, safe_area)
        return

    # 조합을 DFS로 구현 (가지치기 포함)
    for i in range(idx, len(can_build)):
        build_walls(i + 1, selected + [can_build[i]], empty_count)


# 테스트 케이스 실행
for _ in range(T):
    N, M = map(int, input().split())
    lab = [list(map(int, input().split())) for _ in range(N)]
    count =0
    can_build = []  # 벽을 세울 수 있는 위치 (0인 곳)
    virus_start = []  # 바이러스 시작 위치 (2인 곳)
    empty_count = 0  # 전체 빈 공간 개수

    for i in range(N):
        for j in range(M):
            if lab[i][j] == 0:
                can_build.append((i, j))
                empty_count += 1
            elif lab[i][j] == 2:
                virus_start.append((i, j))

    # 최대 안전 영역을 저장할 변수
    max_area = 0

    # 벽 세우기 시작
    build_walls(0, [], empty_count)
    print(count)
    print(max_area)
