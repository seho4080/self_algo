import sys

sys.stdin = open("re_sample_input.txt")

T = int(input())

# T = 3

def find_set(x):
    if x != land_check_list[x]:
        land_check_list[x] = find_set(land_check_list[x])
    return land_check_list[x]

def union(x, y):
    px = find_set(x)
    py = find_set(y)
    if px < py:
        land_check_list[py] = px
    else:
        land_check_list[px] = py


# 그냥 간선을 다 만들고 비교하면서 무식하게 먼저 풀어 봅시다~
# 편하니깐 ^^

for tc in range(1, T+1):
    # 섬의 갯수
    N = int(input())
    # 섬 좌표
    island = []
    min_cost = 0
    x = list(map(int, input().split()))
    y = list(map(int, input().split()))
    for i in range(N):
        island.append((x[i], y[i]))
    # set 섬이 이어졌나 확인
    check_set = set()

    # 섬 부모리스트 초기화 완료
    land_check_list = [0]*N
    for i in range(N):
        land_check_list[i] = i

    E = float(input())
    # print(E)
    # 간선 모음집
    E_list = []
    for i in range(N):
        for j in range(i+1, N):
            # 환경 부담금 E*L*L
            e_fee = E * (((island[i][0] - island[j][0]) ** 2) + ((island[i][1] - island[j][1]) ** 2))
            # print((island[i][0]-island[j][0])**2)
            E_list.append((e_fee, j, i))

    E_list.sort()
    # print(E_list)
    # 총 환경 부담금
    total_fee = 0

    # connected_island = []

    # 연결만 하면 될듯
    # ? 그럼 완전 탐색 해야 하는거 아님?
    # 가지치기 하고 싶은데
    for edge in E_list:
        w, s, e = edge
        # if s in connected_island and e in connected_island:
        #     continue
        if find_set(s) != find_set(e):
            union(s, e)
            # connected_island.append(s)
            # connected_island.append(e)
            total_fee += w
    # 총 환경 부담금이 제일 낮아지는 연결 방법



    total_fee = round(total_fee)
    print(f'#{tc} {total_fee}')
