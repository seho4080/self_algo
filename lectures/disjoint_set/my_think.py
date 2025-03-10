# temp_list = [1,2,3,4]
# group_list = [3,4]

# a = [3]
# print(set(temp_list)-set(group_list))
# print(group_list+a)

# if a[0] in group_list:
#     print("z")

# 어떻게 풀려고 했드라...?
# team_list를 순회하면서 이전에 값에 지금 값이 있으면 + 후 값을 0으로 만들기
# 그리고 인자마다 set을 사용한다. 
# 그리고 인자를 뺸 다음에 그걸 count에 추가하고 
# 마지막에 len(set)을 count에 추가해주면 완성!

import sys
sys.stdin = open('input.txt')

T = int(input())


for tc in range(1, T+1):
    N,M = map(int,input().split())
    # 팀 갯수 
    count=0

    # 초기 인원 set
    personnel =set()
    for o in range(1,N+1):
        personnel.add(o)
    # print(personnel)

    #팀원 만들 리스트
    temp_list = list(map(int, input().split())) 
    team_list =[]
    for i in range(0,len(temp_list),2):
        team_list.append(temp_list[i:i+2])

    for i in range(len(team_list)-1):
        for j in range(i+1,len(team_list)):
            if temp_list[j] == 0 or team_list[i]==0:
                continue
            # print(team_list[i])
            # print(team_list[j])
            for k in range(len(team_list[i])):
                if team_list[i][k] in team_list[j]:
                    team_list[i]= team_list[i]+team_list[j]
                    team_list[j]=[]
        

    for r in range(len(team_list)):
        if team_list[r]==[]:
            continue
        else:
            # print("not empty")
            temp_set = set(team_list[r])
            personnel = personnel - temp_set
            count+=1


    count += len(personnel)

    # print(team_list)


    print(f'#{tc} {count}')
