import socket
import time
import math

# 닉네임을 사용자에 맞게 변경해 주세요.
NICKNAME = 'RMJ_JEK'

# 일타싸피 프로그램을 로컬에서 실행할 경우 변경하지 않습니다.
HOST = '127.0.0.1'
PORT = 1447

# 일타싸피 프로그램과 통신할 때 사용하는 코드값 (변경하지 마세요)
CODE_SEND = 9901
CODE_REQUEST = 9902
SIGNAL_ORDER = 9908
SIGNAL_CLOSE = 9909

# 게임 환경 상수
TABLE_WIDTH = 254
TABLE_HEIGHT = 127
NUMBER_OF_BALLS = 6
HOLES = [[0, 0], [127, 0], [254, 0], [0, 127], [127, 127], [254, 127]]

order = 0
balls = [[0, 0] for _ in range(NUMBER_OF_BALLS)]

sock = socket.socket()
sock.settimeout(10)  # 타임아웃 설정
print(f'Trying to Connect: {HOST}:{PORT}')
try:
    sock.connect((HOST, PORT))
except Exception as e:
    print(f"Connection failed: {e}")
    exit(1)
print(f'Connected: {HOST}:{PORT}')

send_data = f'{CODE_SEND}/{NICKNAME}/'
try:
    sock.send(send_data.encode('utf-8'))
except Exception as e:
    print(f"Error sending initial data: {e}")
    sock.close()
    exit(1)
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
    """목표 공과 가장 가까운 구멍의 좌표를 반환"""
    return min(HOLES, key=lambda hole: distance(target_x, target_y, hole[0], hole[1]))


def calculate_impact_and_power(white_x, white_y, target_x, target_y):
    """
    근사치를 사용하여, 마찰계수와 파워 가중치를 적용한 각도와 힘 계산
      - 마찰계수: 0.02 (예시)
      - 파워 가중치: 1.0 + (마찰계수 * 10) = 1.2
    """
    friction_coefficient = 0.02
    power_weight = 1.0 + friction_coefficient * 10  # 약 1.2

    # 1. 목표 공에서 가장 가까운 구멍 결정
    hole_x, hole_y = find_closest_hole(target_x, target_y)
    hole_radian = math.atan2(hole_y - target_y, hole_x - target_x)

    # 2. 임팩트 포인트 계산 (목표 공에서 구멍 방향으로 5 단위 떨어진 지점)
    impact_x = target_x - (5 * math.cos(hole_radian))
    impact_y = target_y - (5 * math.sin(hole_radian))

    # 3. 흰 공에서 임팩트 포인트까지의 각도 계산 (atan2 사용)
    dx = impact_x - white_x
    dy = impact_y - white_y
    angle = math.degrees(math.atan2(dy, dx))

    # 4. 흰 공과 임팩트 포인트 사이의 거리 계산 후, 힘 산출 (0.8 배수에 파워 가중치 적용)
    d = distance(white_x, white_y, impact_x, impact_y)
    power = min(d * 0.8 * power_weight, 100)
    return angle, power


def play_stage():
    """
    게임 상황에 따라 최적의 각도와 힘을 계산합니다.
    우선순위에 따라 목표 공을 선택하고, 선택된 목표에 대해
    근사치 계산(마찰 보정 포함)을 적용합니다.
    """
    target_x, target_y = None, None
    # 플레이어 순서에 따른 목표 공 선택 우선순위
    priority = [1, 3, 5, 2, 4] if order == 1 else [2, 4, 5, 1, 3]

    # 흰 공의 위치
    white_x, white_y = balls[0][0], balls[0][1]

    # 유효한 목표 공 선택
    for i in priority:
        x, y = balls[i][0], balls[i][1]
        if x != -1 and y != -1:
            target_x, target_y = x, y
            break

    # 조건에 맞는 목표 공이 없으면 기본적으로 마지막 공 선택
    if target_x is None or target_y is None:
        target_x, target_y = balls[5][0], balls[5][1]

    # 근사치를 통한 각도와 힘 계산
    angle, power = calculate_impact_and_power(white_x, white_y, target_x, target_y)
    return angle, power


while True:
    try:
        # 데이터 수신
        recv_data = sock.recv(1024).decode()
        if not recv_data:
            print("No data received. Connection might be closed.")
            break
        print(f'Data Received: {recv_data}')

        # 데이터 파싱 (공의 좌표값)
        split_data = recv_data.split('/')
        idx = 0
        try:
            for i in range(NUMBER_OF_BALLS):
                for j in range(2):
                    balls[i][j] = float(split_data[idx])
                    idx += 1
        except (IndexError, ValueError) as e:
            print(f"Data parsing error: {e}. Requesting data resend.")
            send_data = f'{CODE_REQUEST}/{NICKNAME}/'
            try:
                sock.send(send_data.encode('utf-8'))
            except Exception as send_e:
                print(f"Error sending data request: {send_e}")
            continue

        # 플레이어 순서 혹은 종료 신호 확인
        if balls[0][0] == SIGNAL_ORDER:
            order = int(balls[0][1])
            print(f'\n* You will be the {"first" if order == 1 else "second"} player. *\n')
            continue
        elif balls[0][0] == SIGNAL_CLOSE:
            print("Signal to close received.")
            break

        # 현재 공들의 좌표 출력 (디버깅용)
        print('====== Arrays ======')
        for i in range(NUMBER_OF_BALLS):
            print(f'Ball {i}: {balls[i][0]}, {balls[i][1]}')
        print('====================')

        # 최종 플레이 계산
        angle, power = play_stage()
        merged_data = f'{angle}/{power}/'
        try:
            sock.send(merged_data.encode('utf-8'))
        except Exception as e:
            print(f"Error sending play data: {e}")
            break
        print(f'Data Sent: {merged_data}')

    except socket.timeout:
        print("Socket timeout, retrying...")
        continue
    except Exception as e:
        print(f"Unexpected error: {e}")
        break

sock.close()
print('Connection Closed.\n--------------------')