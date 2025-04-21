# 벨트가 각 칸 위에 있는 로봇과 함께 한 칸 회전한다.
# 가장 먼저 벨트에 올라간 로봇부터, 벨트가 회전하는 방향으로 한 칸 이동할 수 있다면 이동한다. 만약 이동할 수 없다면 가만히 있는다.
# 로봇이 이동하기 위해서는 이동하려는 칸에 로봇이 없으며, 그 칸의 내구도가 1 이상 남아 있어야 한다.
# 올리는 위치에 있는 칸의 내구도가 0이 아니면 올리는 위치에 로봇을 올린다.
# 내구도가 0인 칸의 개수가 K개 이상이라면 과정을 종료한다. 그렇지 않다면 1번으로 돌아간다.

from collections import deque

N, K = map(int, input().split())

conveyor = deque(map(int, input().split()))
robot = deque([0] * (2 * N))

step = 0

while True:
    step += 1

    # step 1: 컨베이어 회전 한칸 씩 움직임
    conveyor.appendleft(conveyor.pop())
    robot.appendleft(robot.pop())
    robot[N - 1] = 0  # 내리는 위치 제거

    # step 2: 로봇 이동
    for i in range(N - 2, -1, -1):
        # 로봇 다음칸 확인 후 컨베이어 내구도 확인
        if robot[i] == 1 and robot[i + 1] == 0 and conveyor[i + 1] > 0:
            robot[i] = 0
            robot[i + 1] = 1

            conveyor[i + 1] -= 1
    robot[N - 1] = 0  # 다시 한 번 내리는 위치 제거

    # step 3: 로봇 올리기
    if conveyor[0] > 0:
        robot[0] = 1
        conveyor[0] -= 1

    # step 4: 내구도 0 개수 확인
    if conveyor.count(0) >= K:
        break

print(step)
