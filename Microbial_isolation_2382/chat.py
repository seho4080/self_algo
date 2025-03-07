import sys

sys.stdin = open("sample_input.txt")

T = int(input())

dx = [-1, 1, 0, 0]  # 행 이동
dy = [0, 0, -1, 1]  # 열 이동
# 반대 방향 전환 (1 <-> 2, 3 <-> 4)
reverse_dir = {1: 2, 2: 1, 3: 4, 4: 3}
for tc in range(1, T + 1):
    # N -> 사각형 길이, M -> 시간, K -> 미생물 갯수
    N, M, K = map(int, input().split())
    micro = []
    # direction, 1=상, 2=하, 3=좌, 4=우
    # x,y,left_mirco,direction
    for _ in range(K):
        micro.append(list(map(int, input().split())))

    # 미생물 죽는 조건
    # 0, 0 ~ N-1 왼쪽줄
    # N-1, 0 ~ N-1 오른쪽줄

    # 0 ~ N-1, N-1 제일 아랫줄
    # 0 ~ N-1, 0 제일 윗줄
    direction = {1: -1, 2: 1, 3: -1, 4: 1}
    # 순차적으로 M번 돌면서 움직이고 값 갱신
    # M 시간 동안 이동 반복
    for _ in range(M):
        # 1. 미생물 이동 처리
        for i in range(len(micro)):
            x, y, count, direction = micro[i]

            # 이동
            nx, ny = x + dx[direction - 1], y + dy[direction - 1]

            # 경계선에 도달하면 절반이 죽고 방향 변경
            if nx == 0 or nx == N - 1 or ny == 0 or ny == N - 1:
                count //= 2
                direction = reverse_dir[direction]

            # 이동 후 위치 갱신
            micro[i] = [nx, ny, count, direction]

        # print(micro)
        # 그 다음에 미생물 만난 거 처리
        # 스택으로 처리 할까?
        same_micro = micro[:]
        visited = [True] * len(micro)
        # 결과 넣을 리스트
        result = []
        for i in range(len(micro)):
            # print(i,"번째 도는중")
            stack = [[0, 0, 0, 0]]
            if visited[i]:
                stack = [micro[i]]
                visited[i] = False
            for j in range(i + 1, len(micro)):
                if (
                    visited[j]
                    and micro[j][0] == stack[0][0]
                    and stack[0][1] == micro[j][1]
                ):
                    # print("뻥이요!")

                    visited[j] = False
                    # print(visited)
                    stack.append(micro[j])

            # print(micro)
            # print('stack',stack)
            if len(stack) > 1:
                # print("들어옴")
                temp = len(stack)
                temp_idx = 0
                temp_max = 0
                temp_sum = 0
                real_to_go = 0
                for temp1 in range(temp):
                    temp_x, temp_y, temp_micro, temp_to_go = stack[temp1]
                    temp_sum += temp_micro
                    if temp_max < temp_micro:
                        temp_max = temp_micro
                        temp_idx = temp1
                        real_to_go = temp_to_go
                append_nx = stack[temp_idx][0]
                append_ny = stack[temp_idx][1]
                # print('??',[append_nx, append_ny, temp_sum, real_to_go])
                # micro.append([append_nx, append_ny, temp_sum, real_to_go])
                result.append([append_nx, append_ny, temp_sum, real_to_go])
            else:
                # print('last_ stack',stack)
                if stack[0][2] != 0:
                    result.append(stack[0])

            # print('result', result)

        micro = result[:]
        # print("1차끝나고", micro)

    result_sum = 0
    for i in range(len(micro)):
        result_sum += micro[i][2]

    print(f'#{tc} {result_sum}')
    # 만났어
    # 근데 순차적으로 가면 이게 안되는데
    # if micro[temp][0] == x and micro[temp][1] == ny:
    #     comapere_x, comepare_y, compare_micro, compare_to_go = micro.pop(temp)
    #     if compare_left_mirco > left_mirco:
    #         left_mirco = left_mirco + compare_left_mirco
    #         to_go = compare_togo
    #     else:
    #         left_mirco = left_mirco + compare_left_mirco
    #         to_go = to_go
