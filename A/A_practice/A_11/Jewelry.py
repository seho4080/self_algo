# [제약사항]
# 1.     칸의 수 N은 5 이상 300 이하이다. (5 ≤ N ≤ 300)
# 2.     기준 칸 M은 1 이상 N이하이다.
# 3.     보석이 하나 이상 있음이 보장된다.

import sys

sys.stdin = open('sample_in.txt')

input = sys.stdin.readline

T = int(input())

# 현재의 위치와 거리가 가장 작은 위치를 찾아간다
# 거리가 가장 작은 위치가 2개 이상일 경우 게임 종료
# 양쪽으로 하나씩 옮기면서 최소의 거리를 파악하면 될 것 같다. 

def find_min_dis_left(start, points, dis):
    # start를 왼쪽으로 옮기는 경우
    end_flag = False
    temp = start
    for i in range(N-M):
        visited = [False]*len(points)
        dis = i
        start = temp 
        start -= i
        flag = True
        if end_flag:
            break
        while flag:
            temp_list = []
            count = 0
            for j in range(len(visited)):
                if visited[j]==True:
                    count+=1
            #visited가 다 방문되었으면 탈출
            if count==len(visited):
                end_flag = True
                break
            for i, point in enumerate(points):
                if not visited[i]:
                    if not temp_list:
                        temp_list.append((abs(point - start),point,i))
                        
                    elif abs(point - start) != temp_list[0][0]:
                        temp_list.append((abs(point - start),point,i))
                        # 거리가 최소인것 정렬
                        temp_list.sort()
                    else:
                        flag = False
                        break
            # 보석 없앤 곳으로 다시 시작 지점 초기화
            # print(temp_list)
            # print(flag)
            a, start ,i= temp_list.pop(0)
            # 보석 하나 없앰
            visited[i]= True
            # print(visited)
    return dis-1

def find_min_dis_right(start, points, dis):
    # start를 오른쪽으로 옮기는 경우
    end_flag = False
    temp = start
    for i in range(N-M):
        visited = [False]*len(points)
        dis = i
        start = temp 
        start += i
        flag = True
        if end_flag:
            break
        while flag:
            temp_list = []
            count = 0
            for j in range(len(visited)):
                if visited[j]==True:
                    count+=1
            #visited가 다 방문되었으면 탈출
            if count==len(visited):
                end_flag = True
                break
            for i, point in enumerate(points):
                # 방문한 적이 없는 곳만 방문
                if not visited[i]:
                    if not temp_list:
                        temp_list.append((abs(point - start),point,i))
                    elif abs(point - start) != temp_list[0][0]:
                        temp_list.append((abs(point - start),point,i))
                        temp_list.sort()
                    else:
                        flag = False
                        break
            # 보석 없앤 곳으로 다시 시작 지점 초기화
            a, start ,i= temp_list.pop(0)
            # 보석 하나 없앰
            visited[i]= True
    return dis


for tc in range(1,T+1):
    N, M = map(int, input().split())
    jewelerys = list(map(int, input().split()))
    start = M-1
    # 보석이 몇번 인덱스에 들어 있나 확인
    jewelery_point =[]
    for i, jewelery in enumerate(jewelerys):
        if jewelery ==1:
            jewelery_point.append(i)
    # print(jewelery_point)
    left_dis = find_min_dis_left(start, jewelery_point,0)
    right_dis = find_min_dis_right(start, jewelery_point,0)
    print(left_dis, right_dis)
    print(f'#{tc} {min(left_dis,right_dis)}')

