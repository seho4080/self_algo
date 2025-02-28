import socket
import time
import math

# 닉네임을 사용자에 맞게 변경해 주세요.
NICKNAME = 'coo_bell'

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
print(f'Trying to Connect: {HOST}:{PORT}')
sock.connect((HOST, PORT))
print(f'Connected: {HOST}:{PORT}')

send_data = f'{CODE_SEND}/{NICKNAME}/'
sock.send(send_data.encode('utf-8'))
print('Ready to play!\n--------------------')


while True:

    # Receive Data
    recv_data = (sock.recv(1024)).decode()
    print(f'Data Received: {recv_data}')

    # Read Game Data
    split_data = recv_data.split('/')
    idx = 0
    try:
        for i in range(NUMBER_OF_BALLS):
            for j in range(2):
                balls[i][j] = float(split_data[idx])
                idx += 1
    except:
        send_data = f'{CODE_REQUEST}/{NICKNAME}'
        sock.send(send_data.encode('utf-8'))
        print("Received Data has been corrupted, Resend Requested.")
        continue

    # Check Signal for Player Order or Close Connection
    if balls[0][0] == SIGNAL_ORDER:
        order = int(balls[0][1])
        print(f'\n* You will be the {"first" if order == 1 else "second"} player. *\n')
        continue
    elif balls[0][0] == SIGNAL_CLOSE:
        break

    # Show Balls' Position
    print('====== Arrays ======')
    for i in range(NUMBER_OF_BALLS):
        print(f'Ball {i}: {balls[i][0]}, {balls[i][1]}')
    print('====================')

    angle = 0.0
    power = 0.0

    ##############################
    # 여기에 코드를 작성하세요.
    ##############################

    # 흰 공 좌표
    whiteBall_x = balls[0][0]
    whiteBall_y = balls[0][1]

    # 목표 공을 선택하는 로직
    targetBall_x = -1
    targetBall_y = -1

    # 선공과 후공에 맞는 공을 선택
    if order == 1:
        # 선공은 1번, 3번, 5번 공을 순서대로 쳐야 함
        for i in [1, 3, 5]:
            if balls[i][0] != -1 and balls[i][1] != -1:
                targetBall_x = balls[i][0]
                targetBall_y = balls[i][1]
                break
    else:
        # 후공은 2번, 4번, 5번 공을 순서대로 쳐야 함
        for i in [2, 4, 5]:
            if balls[i][0] != -1 and balls[i][1] != -1:
                targetBall_x = balls[i][0]
                targetBall_y = balls[i][1]
                break

    print(f"Target Ball: {targetBall_x}, {targetBall_y}")

    if targetBall_x == -1 and targetBall_y == -1:
        targetBall_x = balls[5][0]
        targetBall_y = balls[5][1]

    # 흰 공과 목표 공 간의 거리 계산
    width = abs(targetBall_x - whiteBall_x)
    height = abs(targetBall_y - whiteBall_y)

    # 각도 계산
    radian = math.atan(width / height) if height > 0 else 0
    angle = (180 / math.pi) * radian

    # 목적구가 흰 공과 상하좌우로 일직선상에 위치했을 때 각도 입력
    if whiteBall_x == targetBall_x:
        if whiteBall_y < targetBall_y:
            angle = 0
        else:
            angle = 180
    elif whiteBall_y == targetBall_y:
        if whiteBall_x < targetBall_x:
            angle = 90
        else:
            angle = 270

    # 목적구가 흰 공을 중심으로 3사분면에 위치했을 때 각도를 재계산
    if whiteBall_x > targetBall_x and whiteBall_y > targetBall_y:
        radian = math.atan(width / height)
        angle = (180 / math.pi) * radian + 180
    # 목적구가 흰 공을 중심으로 4사분면에 위치했을 때 각도를 재계산
    elif whiteBall_x < targetBall_x and whiteBall_y > targetBall_y:
        radian = math.atan(height / width)
        angle = (180 / math.pi) * radian + 90
    # 목적구가 흰 공을 중심으로 2사분면에 위치했을 때 각도를 재계산
    elif whiteBall_x > targetBall_x and whiteBall_y < targetBall_y:
        radian = math.atan(height / width)
        angle = (180 / math.pi) * radian + 270

    # distance: 두 점(좌표) 사이의 거리를 계산
    distance = math.sqrt(width**2 + height**2)

    # power: 거리 distance에 따른 힘의 세기를 계산
    if distance < 20:
        power = 100
    # 가까운 특정 범위 내에서 공의 위치를 조정
    elif 0 < targetBall_x < 15 and 118 < targetBall_y < 122:
        power = distance * 0.3
        angle = angle - 0.2
    elif 0 < targetBall_x < 10 and 110 < targetBall_y < 118:
        power = distance * 0.3
        angle = angle + 0.2
    elif 0 < targetBall_x < 15 and 0 < targetBall_y < 10:
        power = distance * 0.3
        angle = angle - 0.2
    elif 0 < targetBall_x < 10 and 0 < targetBall_y < 15:
        power = distance * 0.3
        angle = angle + 0.2
    elif 245 < targetBall_x < 255 and 0 < targetBall_y < 10:
        power = distance * 0.3
        angle = angle - 0.2
    elif 249 < targetBall_x < 255 and 10 < targetBall_y < 20:
        power = distance * 0.3
        angle = angle + 0.2
    elif 249 < targetBall_x < 255 and 110 < targetBall_y < 122:
        power = distance * 0.3
        angle = angle + 0.2
    elif 240 < targetBall_x < 255 and 110 < targetBall_y < 122:
        power = distance * 0.3
        angle = angle - 0.2
    else:
        power = 1e2

    ##############################
    # 여기에 계산된 angle과 power를 사용합니다.
    ##############################

    merged_data = f'{angle}/{power}/'
    sock.send(merged_data.encode('utf-8'))
    print(f'Data Sent: {merged_data}')

sock.close()
print('Connection Closed.\n--------------------')
