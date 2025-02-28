import socket
import time
import math

def is_on_line(x1, y1, x2, y2, ball_x, ball_y, epsilon=1e-5):
    """두 점 (x1, y1), (x2, y2) 사이의 직선 위에 (ball_x, ball_y)가 있는지 확인"""
    # 직선의 기울기와 공이 직선에 가까운지 확인
    if x2 - x1 == 0:  # 수직선인 경우
        return abs(ball_x - x1) < epsilon and min(y1, y2) <= ball_y <= max(y1, y2)
    if y2 - y1 == 0:  # 수평선인 경우
        return abs(ball_y - y1) < epsilon and min(x1, x2) <= ball_x <= max(x1, x2)

    # 기울기 계산
    slope = (y2 - y1) / (x2 - x1)
    intercept = y1 - slope * x1

    # 공이 직선에 가까운지 확인
    return abs(ball_y - (slope * ball_x + intercept)) < epsilon and min(x1, x2) <= ball_x <= max(x1, x2)



# 닉네임을 사용자에 맞게 변경해 주세요.
NICKNAME = 'B0004_1335420'

# 일타싸피 프로그램을 로컬에서 실행할 경우 변경하지 않습니다.
HOST = '127.0.0.1'

# 일타싸피 프로그램과 통신할 때 사용하는 코드값으로 변경하지 않습니다.
PORT = 1447
CODE_SEND = 9901
CODE_REQUEST = 9902
SIGNAL_ORDER = 9908
SIGNAL_CLOSE = 9909


# 게임 환경에 대한 상수입니다.
TABLE_WIDTH = 254
TABLE_HEIGHT = 127
NUMBER_OF_BALLS = 6
HOLES = [[0, 0], [127, 0], [254, 0], [0, 127], [127, 127], [254, 127]]

order = 0
balls = [[0, 0] for i in range(NUMBER_OF_BALLS)]

sock = socket.socket()
print('Trying to Connect: %s:%d' % (HOST, PORT))
sock.connect((HOST, PORT))
print('Connected: %s:%d' % (HOST, PORT))

send_data = '%d/%s' % (CODE_SEND, NICKNAME)
sock.send(send_data.encode('utf-8'))
print('Ready to play!\n--------------------')
init = 0


while True:

    # Receive Data
    recv_data = (sock.recv(1024)).decode()
    print('Data Received: %s' % recv_data)

    # Read Game Data
    split_data = recv_data.split('/')
    idx = 0
    try:
        for i in range(NUMBER_OF_BALLS):
            for j in range(2):
                balls[i][j] = float(split_data[idx])
                idx += 1
    except:
        send_data = '%d/%s' % (CODE_REQUEST, NICKNAME)
        print("Received Data has been currupted, Resend Requested.")
        continue

    # Check Signal for Player Order or Close Connection
    if balls[0][0] == SIGNAL_ORDER:
        order = int(balls[0][1])
        print('\n* You will be the %s player. *\n' % ('first' if order == 1 else 'second'))
        continue
    elif balls[0][0] == SIGNAL_CLOSE:
        break

    # Show Balls' Position
    print('====== Arrays ======')
    for i in range(NUMBER_OF_BALLS):
        print('Ball %d: %f, %f' % (i, balls[i][0], balls[i][1]))
    print('====================')

    angle = 0.0
    power = 0.0

    ##############################
    # 이 위는 일타싸피와 통신하여 데이터를 주고 받기 위해 작성된 부분이므로 수정하면 안됩니다.
    #
    # 모든 수신값은 변수, 배열에서 확인할 수 있습니다.
    #   - order: 1인 경우 선공, 2인 경우 후공을 의미
    #   - balls[][]: 일타싸피 정보를 수신해서 각 공의 좌표를 배열로 저장
    #     예) balls[0][0]: 흰 공의 X좌표
    #         balls[0][1]: 흰 공의 Y좌표
    #         balls[1][0]: 1번 공의 X좌표
    #         balls[4][0]: 4번 공의 X좌표
    #         balls[5][0]: 마지막 번호(8번) 공의 X좌표

    # 여기서부터 코드를 작성하세요.
    # 아래에 있는 것은 샘플로 작성된 코드이므로 자유롭게 변경할 수 있습니다.




    # whiteBall_x, whiteBall_y: 흰 공의 X, Y좌표를 나타내기 위해 사용한 변수
    whiteBall_x = balls[0][0]
    whiteBall_y = balls[0][1]

    # targetBall_x, targetBall_y: 목적구의 X, Y좌표를 나타내기 위해 사용한 변수
    # print(balls)
    # targetBall_x = -1
    # targetBall_y = -1
    # if order == 1:
    #     for i in [1, 3]:  # 1번, 3번 공을 차례로 검사
    #         if balls[i][0] != -1:
    #             targetBall_x = balls[i][0]
    #             targetBall_y = balls[i][1]
    #             break
    #     # 후공인 경우 2번과 4번 공을 먼저 넣음
    # elif order == 2:
    #     for i in [2, 4]:  # 2번, 4번 공을 차례로 검사
    #         if balls[i][0] != -1:
    #             targetBall_x = balls[i][0]
    #             targetBall_y = balls[i][1]
    #             break
    #
    # if targetBall_x == -1 and targetBall_y == -1:
    #     # 모든 공을 넣었다면 검은 공(8번 공)을 목표로 설정
    #     targetBall_x = balls[5][0]
    #     targetBall_y = balls[5][1]
    #
    #
    # print(targetBall_x)
    # print(targetBall_y)

    targetBall_x = -1
    targetBall_y = -1
    if order == 1:
        for i in [1, 3]:  # 1번, 3번 공을 차례로 검사
            if balls[i][0] != -1:
                targetBall_x = balls[i][0]
                targetBall_y = balls[i][1]

                # 흰 공과 목표 공 사이에 다른 공이 있는지 확인
                blocked = False
                for j in range(1, NUMBER_OF_BALLS):
                    if j != i and balls[j][0] != -1 and is_on_line(whiteBall_x, whiteBall_y, targetBall_x, targetBall_y,
                                                                   balls[j][0], balls[j][1]):
                        blocked = True
                        break

                if not blocked:  # 다른 공이 없으면 목표 공으로 선택
                    break
                else:
                    targetBall_x = -1  # 다른 공이 방해하면 목표 공을 초기화하고, 다른 공을 선택

    elif order == 2:
        for i in [2, 4]:  # 2번, 4번 공을 차례로 검사
            if balls[i][0] != -1:
                targetBall_x = balls[i][0]
                targetBall_y = balls[i][1]

                # 흰 공과 목표 공 사이에 다른 공이 있는지 확인
                blocked = False
                for j in range(1, NUMBER_OF_BALLS):
                    if j != i and balls[j][0] != -1 and is_on_line(whiteBall_x, whiteBall_y, targetBall_x, targetBall_y,
                                                                   balls[j][0], balls[j][1]):
                        blocked = True
                        break

                if not blocked:  # 다른 공이 없으면 목표 공으로 선택
                    break
                else:
                    targetBall_x = -1  # 다른 공이 방해하면 목표 공을 초기화하고, 다른 공을 선택

    if targetBall_x == -1 and targetBall_y == -1:
        # 모든 공을 넣었다면 검은 공(8번 공)을 목표로 설정
        targetBall_x = balls[5][0]
        targetBall_y = balls[5][1]




    # width, height: 목적구와 흰 공의 X좌표 간의 거리, Y좌표 간의 거리
    width = abs(targetBall_x - whiteBall_x)
    height = abs(targetBall_y - whiteBall_y)

    # radian: width와 height를 두 변으로 하는 직각삼각형의 각도를 구한 결과
    #   - 1radian = 180 / PI (도)
    #   - 1도 = PI / 180 (radian)
    # angle: 아크탄젠트로 얻은 각도 radian을 degree로 환산한 결과
    radian = math.atan(width / height) if height > 0 else 0
    angle = 180 / math.pi * radian

    # 목적구와 가장 가까운 홀이 어디인지 탐색
    possible_distance = float('inf')
    shortest_hole = [None, None]
    for HOLE_idx in range(6):
        target_distance = math.sqrt((HOLES[HOLE_idx][0] - targetBall_x)**2 + (HOLES[HOLE_idx][1] - targetBall_y)**2)
        if whiteBall_y < HOLES[HOLE_idx][1]:
            if whiteBall_y <= targetBall_y < HOLES[HOLE_idx][1]:
                if possible_distance > target_distance:
                    possible_distance = target_distance
                    shortest_hole = [HOLES[HOLE_idx][0], HOLES[HOLE_idx][1]]
        elif whiteBall_y > HOLES[HOLE_idx][1]:
            if HOLES[HOLE_idx][1] < targetBall_y <= whiteBall_y:
                if possible_distance > target_distance:
                    possible_distance = target_distance
                    shortest_hole = [HOLES[HOLE_idx][0], HOLES[HOLE_idx][1]]

    print('shortest hole is', shortest_hole)

    # 목적구와 홀의 각도 계산
    # 1사분면
    if shortest_hole[1] - targetBall_y > 0 and shortest_hole[0] - targetBall_x > 0:
        radian_2 = math.atan((shortest_hole[1] - targetBall_y) / (shortest_hole[0] - targetBall_x))
    # 2사분면
    elif shortest_hole[1] - targetBall_y > 0 and shortest_hole[0] - targetBall_x < 0:
        radian_2 = -math.atan((shortest_hole[1] - targetBall_y) / (shortest_hole[0] - targetBall_x))
    # 3사분면
    elif shortest_hole[1] - targetBall_y < 0 and shortest_hole[0] - targetBall_x < 0:
        radian_2 = math.atan((shortest_hole[1] - targetBall_y) / (shortest_hole[0] - targetBall_x))
    # 4사분면
    elif shortest_hole[1] - targetBall_y < 0 and shortest_hole[0] - targetBall_x > 0:
        radian_2 = -math.atan((shortest_hole[1] - targetBall_y) / (shortest_hole[0] - targetBall_x))

    print('radian_2 is', radian_2)
    print(shortest_hole[1] - targetBall_y)
    print(shortest_hole[0] - targetBall_x)
    # 타겟해야하는 좌표 계산
    # 1사분면
    if shortest_hole[1] - targetBall_y > 0 and shortest_hole[0] - targetBall_x > 0:
        dx = 5.73 * math.cos(radian_2)
        dy = 5.73 * math.sin(radian_2)
        print('홀이 1분면')
    # 2사분면
    elif shortest_hole[1] - targetBall_y > 0 and shortest_hole[0] - targetBall_x < 0:
        dx = -5.73 * math.cos(radian_2)
        dy = 5.73 * math.sin(radian_2)
        print('홀이 2분면')
    # 3사분면
    elif shortest_hole[1] - targetBall_y < 0 and shortest_hole[0] - targetBall_x < 0:
        dx = -5.73 * math.cos(radian_2)
        dy = -5.73 * math.sin(radian_2)
        print('홀이 3분면')
    # 4사분면
    elif shortest_hole[1] - targetBall_y < 0 and shortest_hole[0] - targetBall_x > 0:
        dx = 5.73 * math.cos(radian_2)
        dy = -5.73 * math.sin(radian_2)
        print('홀이 4분면')

    print('dx, dy is', dx, dy)
    target_x = targetBall_x - dx
    target_y = targetBall_y - dy
    print('타켓 좌표는', target_x, target_y)

    # width, height 재조정
    # 1사분면
    if target_y - whiteBall_y > 0 and target_x - whiteBall_x > 0:
        radian = math.atan((target_y - whiteBall_y) / (target_x - whiteBall_x))
        angle = 90 - 180 / math.pi * radian
        print('타겟이 1분면')
    # 2사분면
    elif target_y - whiteBall_y > 0 and target_x - whiteBall_x < 0:
        radian = -math.atan((target_y - whiteBall_y) / (target_x - whiteBall_x))
        angle = 270 + 180 / math.pi * radian
        print('타겟이 2분면')
    # 3사분면
    elif target_y - whiteBall_y < 0 and target_x - whiteBall_x < 0:
        radian = math.atan((target_y - whiteBall_y) / (target_x - whiteBall_x))
        angle = 180 + (90 - 180 / math.pi * radian)
        print('타겟이 3분면')
    # 4사분면
    elif target_y - whiteBall_y < 0 and target_x - whiteBall_x > 0:
        radian = -math.atan((target_y - whiteBall_y) / (target_x - whiteBall_x))
        angle = 90 + 180 / math.pi * radian
        print('타겟이 4분면')
    print('radian is', radian)
    print('angle is', angle)

    width = abs(target_x - whiteBall_x)
    height = abs(target_y - whiteBall_y)


    #
    # # 목적구가 흰 공과 상하좌우로 일직선상에 위치했을 때 각도 입력
    # if whiteBall_x == targetBall_x:
    #     if whiteBall_y < targetBall_y:
    #         angle = 0
    #     else:
    #         angle = 180
    # elif whiteBall_y == targetBall_y:
    #     if whiteBall_x < targetBall_x:
    #         angle = 90
    #     else:
    #         angle = 270
    #
    # # 목적구가 흰 공을 중심으로 3사분면에 위치했을 때 각도를 재계산
    # if whiteBall_x > targetBall_x and whiteBall_y > targetBall_y:
    #     radian = math.atan(width / height)
    #     angle = (180 / math.pi * radian) + 180
    #
    # # 목적구가 흰 공을 중심으로 4사분면에 위치했을 때 각도를 재계산
    # elif whiteBall_x < targetBall_x and whiteBall_y > targetBall_y:
    #     radian = math.atan(height / width)
    #     angle = (180 / math.pi * radian) + 90

    # distance: 두 점(좌표) 사이의 거리를 계산
    distance = math.sqrt(width**2 + height**2)

    # power: 거리 distance에 따른 힘의 세기를 계산
    if distance <= 64:
        # distance가 0에서 64까지일 때, power는 64에서 32까지 감소
        power = 64 - (distance / 64) * (64 - 32)
    elif distance <= 128:
        # distance가 64에서 128까지일 때, power는 distance * 0.5
        power = distance * 0.5
    else:
        # distance가 129에서 256까지일 때, power는 distance * 0.3
        power = distance * 0.3





    # 주어진 데이터(공의 좌표)를 활용하여 두 개의 값을 최종 결정하고 나면,
    # 나머지 코드에서 일타싸피로 값을 보내 자동으로 플레이를 진행하게 합니다.
    #   - angle: 흰 공을 때려서 보낼 방향(각도)
    #   - power: 흰 공을 때릴 힘의 세기
    #
    # 이 때 주의할 점은 power는 100을 초과할 수 없으며,
    # power = 0인 경우 힘이 제로(0)이므로 아무런 반응이 나타나지 않습니다.
    #
    # 아래는 일타싸피와 통신하는 나머지 부분이므로 수정하면 안됩니다.
    ##############################

    merged_data = '%f/%f/' % (angle, power)
    sock.send(merged_data.encode('utf-8'))
    print('Data Sent: %s' % merged_data)

sock.close()
print('Connection Closed.\n--------------------')