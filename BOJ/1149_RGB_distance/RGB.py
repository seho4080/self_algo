import sys
sys.stdin = open("input1.txt")

T = int(input())

# 완전 탐색
# def combi(RGB, start, min1):
#     global temp_min
#     mm =min1
#     for i in range(start,N):
#         combi(RGB,i+1, mm)
#     pass


def backtrack(depth, total, prev_color):
    global temp_min

    # 가지치기 (이미 최소값보다 크면 종료)
    if total >= temp_min:
        # print("?")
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


for tc in range(1,T+1):
    N = int(input())
    RGB=[]
    for _ in range(N):
        RGB.append(list(map(int,input().split())))

    # 완전 탐색
    # greedy하게 구한 것을 일단 min값으로 놓고
    # min 값이랑 비교하는 가지치기하면서 케이스 줄이기

    temp_min = 0
    temp_RGB = [row[:] for row in RGB]
    visited = [[True]*3 for _ in range(N+1)]
    # print(visited)

    for i in range(N):
        for j in range(3):
            if not visited[i][j]:
                temp_RGB[i][j]=10000

        min_value = min(temp_RGB[i])
        temp_min += min_value
        visited[i+1][temp_RGB[i].index(min_value)] = False

        # print(RGB[i].index(min(RGB[i])))
        # print(RGB[0][1])
        # RGB[i].pop([RGB[i].index(min(RGB[i]))])
        # print(RGB[i+1])
    # print(visited)
    # print(RGB)
    backtrack(0, 0, -1)
    print(temp_min)
