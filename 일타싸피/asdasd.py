import socket
import time
import math

# 닉네임을 사용자에 맞게 변경해 주세요.
NICKNAME = 'RMJ_JEK'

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


def distance(x1, y1, x2, y2):
    """두 점 (x1, y1)과 (x2, y2) 사이의 거리 계산"""
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def get_angle(x1, y1, x2, y2):
    """두 점 (x1, y1)과 (x2, y2) 사이의 각도 계산"""
    dx = x2 - x1
    dy = y2 - y1
    return math.degrees(math.atan2(dy, dx))


def find_closest_hole(target_x, target_y):
    """목표 공과 가장 가까운 구멍을 찾는 함수"""
    closest_hole = min(HOLES, key=lambda hole: distance(target_x, target_y, hole[0], hole[1]))
    return closest_hole


def calculate_impact_and_power(white_x, white_y, target_x, target_y):
    """목표 공과 구멍을 향한 각도와 힘 계산"""
    hole_x, hole_y = find_closest_hole(target_x, target_y)
    hole_radian = math.atan2(hole_y - target_y, hole_x - target_x)

    impact_x = target_x - (5 * math.cos(hole_radian))
    impact_y = target_y - (5 * math.sin(hole_radian))

    dx = white_x - impact_x
    dy = white_y - impact_y

    turn_radian = math.atan2(dx, dy)
    angle = math.degrees(turn_radian) % 360 - 180

    power = min(distance(white_x, white_y, impact_x, impact_y) * 0.8, 100)
    return angle, power


def play_stage():
    """게임의 현재 상태에 맞는 최적의 각도와 힘을 계산"""
    priority = [1, 3, 5, 2, 4] if order == 1 else [2, 4, 5, 1, 3]

    # 흰공 위치
    white_x, white_y = balls[0][0], balls[0][1]

    # 목표 구 찾기
    for i in priority:
        if balls[i][0] != -1 and balls[i][1] != -1:
            target_x, target_y = balls[i][0], balls[i][1]
            break

    # 만약 목표 공이 없다면 8번 공을 선택
    if target_x is None or target_y is None:
        target_x, target_y = balls[5][0], balls[5][1]

    # 간단한 휴리스틱을 사용하여 각도와 힘을 계산
    angle, power = calculate_impact_and_power(white_x, white_y, target_x, target_y)

    return angle, power


while True:
    try:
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

        # 최종 플레이 계산
        angle, power = play_stage()

        # 주어진 데이터(공의 좌표)를 활용하여 두 개의 값을 최종 결정하고 나면,
        # 나머지 코드에서 일타싸피로 값을 보내 자동으로 플레이를 진행하게 합니다.
        merged_data = f'{angle}/{power}/'
        sock.send(merged_data.encode('utf-8'))
        print(f'Data Sent: {merged_data}')

    except Exception as e:
        print(f"Error: {e}")
        break

sock.close()
print('Connection Closed.\n--------------------')
