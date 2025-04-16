from collections import deque

N, K = map(int, input().split())

# 몇 단계가 진행중일 때 종료가 되었는지 출력

conveyor = deque(map(int, input().split()))

robot = [0] * N*2

while True:


    
     
    
    # step1 
    # 컨베이너 벨트 로봇을 자동으로 한칸 움직임
    conveyor.appendleft(conveyor.pop())


    # 로봇이 N이 되면 바로 N+1에 로봇을 옮기나? 스스로 움직이지 않고?
    for i in range(len(robot)-1, -1, -1):
        if i == len(robot)-1:
            robot[i] = 1
        else:
            if robot[i] == 1:
                robot[i+1] = 1
                robot[i] = 0

        
    # step2

    # 가장 먼저 올라간 로봇부터 로봇을 움직임 
    # 앞 칸에 내구도가 1이상 남아 있어야 함 and 앞 칸에 로봇이 없어야 함

    # step3
    # 올리는 위치에 내구도가 0이 아니면 올리는 위치에 로봇을 올린다. 
    if conveyor[0]>0:
        conveyor[0]-=1
        robot[0]=1
    # step4
    # 내구도가 0인거 확인
    if conveyor.count(0) >= K:
        print("end")