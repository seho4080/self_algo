T = int(input())

# case 나눠서 확인을 해봐야... 
# start -> end 바로 가냐 
# start -> 아무 convini -> end ?
# start -> 모든 convini -> end ?

# 편의점이 100개까지 가능하다.. 100!?


# 거리 차이가 가장 작은 곳으로 계속 가면 되나?
# 근데 같은 거리일 경우에는? 그리고 가까운곳 으로만 가는데 도착지점이랑 멀어지면?
# 가까운 곳에서 endpoint까지 거리가 가장 가까운 곳으로 가는 것으로 만들어야 함
# 가는 순서가 어떻게 되어야 하나?
# start -> 가장 가까우면서 ,end_point와 거리가 가까운 곳 -> ... -> ... -> endpoint
# start_point -> end_point 갈 수 있나 확인하고 안되면, convini 거리 확인
# convini에서 삭제하고 그걸 다시 start_point 로 바꾸고 


for _ in range(1,T+1):
    N  = int(input())
    start_point = list(map(int, input().split()))
    convinis = [list(map(int, input().split())) for _ in range(N)]
    end_point = list(map(int, input().split()))
    # print(start_point)
    # print(convini)
    # print(end_point)
        
    while True:
        start_to_convini, end_to_convini = 0, 0
        current_distance =[]
        # print("start_point", start_point)
        if abs(start_point[0]-end_point[0]) + abs(start_point[1]-end_point[1]) <=1000:
            print('happy')
            break
        idx=0
        # 편의점에 모든 요소가 없어진 경우
        if not convinis:
            print('sad')
            break
        
        # print(convinis)
        for convini in convinis:
            start_to_convini = abs(start_point[0]- convini[0]) + abs(start_point[1] - convini[1])
            end_to_convini = abs(end_point[0]- convini[0]) + abs(end_point[1] - convini[1])
            current_distance.append((start_to_convini, end_to_convini, idx))
            idx +=1
        
        # convini와  start_point, end_point 최단 거리 찾기
        current_distance.sort(key = lambda x : (x[0], x[1]))
        
        # start_point와 convini 간의 차이가 1000이상이면 다음으로 못감
        if current_distance[0][0]>1000:
            print('sad')
            break
        else:
            start_point = convinis[current_distance[0][2]]
            convinis.pop(current_distance[0][2])
        
        

