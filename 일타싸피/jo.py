import socket
import time
import math

def is_on_line(x1, y1, x2, y2, ball_x, ball_y, epsilon=1e-5):
    """두 점 (x1, y1), (x2, y2) 사이의 직선 위에 (ball_x, ball_y)가 있는지 확인"""
    if x2 - x1 == 0:
        return abs(ball_x - x1) < epsilon and min(y1, y2) <= ball_y <= max(y1, y2)
    if y2 - y1 == 0:
        return abs(ball_y - y1) < epsilon and min(x1, x2) <= ball_x <= max(x1, x2)
    slope = (y2 - y1) / (x2 - x1)
    intercept = y1 - slope * x1
    return abs(ball_y - (slope * ball_x + intercept)) < epsilon and min(x1, x2) <= ball_x <= max(x1, x2)


# 닉네임, 호스트, 포트 등 설정
NICKNAME = 'sesese'
HOST = '127.0.0.1'
PORT = 1447
CODE_SEND = 9901
CODE_REQUEST = 9902
SIGNAL_ORDER = 9908
SIGNAL_CLOSE = 9909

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


def distance(x1, y1, x2, y2):
    return math.hypot(x2 - x1, y2 - y1)


def findhole(target_x, target_y):
    """목표공 (target_x, target_y)와 가장 가까운 홀의 좌표를 반환"""
    min_dist = float('inf')
    best_hole = None
    for hole_x, hole_y in HOLES:
        d = distance(target_x, target_y, hole_x, hole_y)
        if d < min_dist:
            min_dist = d
            best_hole = (hole_x, hole_y)
    return best_hole


def compute_power(d):
    """거리 d에 따라 세밀하게 파워를 조절합니다."""
    if d < 20:
        power = 20
    elif d < 80:
        power = 20 + (d - 20) * 1.0
    else:
        power = 80 + (d - 80) * 0.5
    return min(power, 100)


def tryturn(white_x, white_y, target_x, target_y):
    # 목표공과 가장 가까운 홀 찾기
    hole_x, hole_y = findhole(target_x, target_y)
    # 목표공과 홀 사이의 거리 계산
    d_target_hole = distance(target_x, target_y, hole_x, hole_y)
    # 임팩트 오프셋: 목표공과 홀 사이 거리의 10%를 사용 (최대 5)
    offset = min(5, d_target_hole * 0.1)
    # 홀과 목표공 사이 벡터의 라디안
    hole_radian = math.atan2(hole_y - target_y, hole_x - target_x)
    # 임팩트 지점: 목표공에서 offset 만큼 반대 방향으로 이동
    impact_x = target_x - offset * math.cos(hole_radian)
    impact_y = target_y - offset * math.sin(hole_radian)
    dx = white_x - impact_x
    dy = white_y - impact_y
    turn_radian = math.atan2(dx, dy)
    angle = math.degrees(turn_radian) % 360 - 180
    d_white = distance(white_x, white_y, impact_x, impact_y)
    power = compute_power(d_white)
    return angle, power


def select_target_closest():
    """
    흰 공을 제외한 모든 목표공(인덱스 1부터 NUMBER_OF_BALLS-1)의
    각 공이 홀에 얼마나 가까운지 계산하여, 가장 가까운 공을 선택합니다.
    """
    best_target = None
    min_dist_to_hole = float('inf')
    for i in range(1, NUMBER_OF_BALLS):
        x, y = balls[i][0], balls[i][1]
        if x == -1 or y == -1:
            continue  # 이미 넣은 공은 무시
        hole = findhole(x, y)
        d = distance(x, y, hole[0], hole[1])
        if d < min_dist_to_hole:
            min_dist_to_hole = d
            best_target = (x, y)
    # 유효한 목표공이 없으면 검은 공(8번 공, index 5)을 선택
    if best_target is None:
        best_target = (balls[5][0], balls[5][1])
    return best_target


def play_stage():
    # 흰 공 위치
    white_x, white_y = balls[0][0], balls[0][1]
    # 목표공 선택: 홀에 가장 가까운 공을 타겟팅
    target_x, target_y = select_target_closest()
    angle, power = tryturn(white_x, white_y, target_x, target_y)
    return angle, power


while True:
    recv_data = sock.recv(1024).decode()
    print('Data Received: %s' % recv_data)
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

    if balls[0][0] == SIGNAL_ORDER:
        order = int(balls[0][1])
        print('\n* You will be the %s player. *\n' % ('first' if order == 1 else 'second'))
        continue
    elif balls[0][0] == SIGNAL_CLOSE:
        break

    print('====== Arrays ======')
    for i in range(NUMBER_OF_BALLS):
        print('Ball %d: %f, %f' % (i, balls[i][0], balls[i][1]))
    print('====================')

    angle, power = play_stage()
    merged_data = '%f/%f/' % (angle, power)
    sock.send(merged_data.encode('utf-8'))
    print('Data Sent: %s' % merged_data)

sock.close()
print('Connection Closed.\n--------------------')
