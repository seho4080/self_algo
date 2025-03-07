import sys

sys.stdin = open("sample_input.txt")

T = int(input())
# T = 2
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

    for m in range(M):
        for k in range(len(micro)):
            row, col, left_mirco, to_go = micro[k]
            # 위로 가는 케이스
            if to_go == 1:
                n_row = row + direction[to_go]
                # 미생물 죽는 조건
                if n_row == 0:
                    # print("죽어")
                    to_go = 2
                    micro[k] = [n_row, col, int(left_mirco / 2), to_go]
                    continue
                # 안죽고 위로 감
                micro[k] = [n_row, col, left_mirco, to_go]
                continue
            # 아래로 가는 케이스
            elif to_go == 2:
                n_row = row + direction[to_go]
                # 미생물 죽는 조건
                if n_row== N-1:
                    # print("죽어")
                    to_go = 1
                    micro[k] = [n_row, col, int(left_mirco / 2), to_go]
                    continue
                # 안죽고 아래로 감
                micro[k] = [n_row, col, left_mirco, to_go]
                continue
            # 왼쪽으로 가는 케이스
            elif to_go == 3:
                n_col = col + direction[to_go]
                # 미생물 죽는 조건
                if n_col == 0:
                    # print("죽어")
                    to_go = 4
                    micro[k] = [row, n_col, int(left_mirco / 2), to_go]
                    continue
                # 안죽고 왼쪽감
                micro[k] = [row, n_col, left_mirco, to_go]
                continue
            # 오른쪽으로 가는 케이스
            elif to_go == 4:
                n_col = col+ direction[to_go]
                # 미생물 죽는 조건
                if n_col == N-1:
                    # print("죽어")
                    to_go = 3
                    micro[k] = [row, n_col, int(left_mirco / 2), to_go]
                # 안죽고 오른쪽감
                micro[k] = [row, n_col, left_mirco, to_go]
                continue

        # 그 다음에 미생물 만난 거 처리
        # 스택으로 처리 할까?
        same_micro = micro[:]
        visited=[True]*len(micro)
        # 결과 넣을 리스트
        result = []
        for i in range(len(micro)):
            # print(i,"번째 도는중")
            stack=[[0,0,0,0]]
            if visited[i]:
                stack = [micro[i]]
                visited[i]=False
            for j in range(i+1, len(micro)):
                if visited[j] and micro[j][0] == stack[0][0] and stack[0][1] == micro[j][1]:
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
                if stack[0][2]!=0:
                    result.append(stack[0])

            # print('result', result)

        micro =result[:]
        # print("1차끝나고", micro)
        
    result_sum =0
    for i in range(len(micro)):
        result_sum += micro[i][2]
    
    print(result_sum)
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
