import copy
import sys
sys.stdin = open("sample_input.txt")

def cal_honey(honey_map,count):
    # 2개를 선택 해야함 
    # 하나 선택하고 숫자 0으로 만들고 중복 선택 안되게 만들면 되나?
    # 첫번째 선택이 끝까지 가면 더 이상 진행 안되도록 만듬 
    # 종료조건 두개 선택 되서 최댓값이랑 비교하고 리턴?
    # for 문이랑 재귀랑 섞어서 쓰면 어떨까?
    
    # global max_hoeny
    #
    # count+=1
    # if count==2:
    #     return
    #
    # for i in range(col):
    #     for j in range(len(honey_map[0])-select+1):
    #         select_honey = honey_map[i][j:j+select]
    #         honey_map[i][j:j+select]=0
    #
    pass


def best_combi(select_list, start, max_val, temp_list, best_result):

    if sum(temp_list) > max_val:
        return best_result

    temp2 = 0
    for j in range(len(temp_list)):
        temp2 += temp_list[j]**2

    best_result = max(max_val, temp2)

    for i in range(start, len(select_list)):
        temp_list.append(select_list[i])
        best_combi(select_list,start+1,max_val,temp_list,best_result)
        temp_list.pop()

    return  best_result

T = int(input())

T=1
for tc in range(1,T+1):
    condition =list(map(int, input().split()))
    col, select, select_max_val = condition
    
    honey_map =[]
    for _ in range(col):
        honey_map.append(list(map(int,input().split())))
    
    #꿀을 모은 경우 모음집 
    hoeny_list = []

    #꿀을 제일 많이 모은 경우 
    max_hoeny = 0
    

    # 3개에서 3개 뽑는거는 1번 
    # 4개에서 2개 뽑는거는 3번 
    # 4개에서 3개 뽑는거는 2번

    # 2개를 뽑는거임
    
    for i in range(col):
        for j in range(len(honey_map[0])-select+1):
            select_first = honey_map[i][j:j+select]
            # honey_map[i][j:j+select]=0
            temp = copy.deepcopy( honey_map)
            for l in range(select):
                temp[i][j+l]=0
            # print(temp)
            # print(select_first)
            # 주어진 select_max_val 보다 크면 제일 작은 값부터 삭제
            # 조건 바꿔야함
            select_temp_list = []
            best_result=0
            best_result = best_combi(select_first, 0, select_max_val, select_temp_list, best_result)
            # while sum(select_first)>select_max_val:
            #     if sum(select_first)>select_max_val:
            #         select_first = sorted(select_first, reverse=True)
            #         select_first.pop()
            
            # 안에 있는 값 제곱으로 변경
            # for pp in range(len(select_first)):
            #     select_first[pp]= select_first[pp]**2

            # 두 번째 집합 선택
            for e in range(col):
                # print("두번째 시작")

                for k in range(len(honey_map[0])-select+1):
                    second_select = honey_map[e][k:k + select]
                    if 0 in second_select:
                        continue

                    # print("while문 돌아간다. ")
                    # print(second_select)
                    select_temp_list = []
                    best_result2 = 0
                    best_result2 = best_combi(second_select, 0, select_max_val, select_temp_list, best_result2)

                    # while sum(second_select) > select_max_val:
                        # if sum(second_select) > select_max_val:
                        #     second_select= sorted(second_select, reverse=True)
                        #     second_select.pop()
                    # print("두번째 제곱한다.")
                    # for pp in range(len(second_select)):
                    #     second_select[pp] = second_select[pp]**2
                    # print(select_first,  second_select)
                    print(best_result, best_result2)
                    r_best_result = best_result+best_result2
                    # temp1 = sum(select_first)+sum(second_select)
                    if len(hoeny_list) == 0:
                        hoeny_list.append(r_best_result)
                    elif max(hoeny_list) < r_best_result:
                        hoeny_list.append(r_best_result)
    
    print(f'#{tc} {max(hoeny_list)}')
