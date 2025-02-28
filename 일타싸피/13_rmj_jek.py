import socket
import time
import math

# 닉네임을 사용자에 맞게 변경해 주세요.
NICKNAME = 'original'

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

    # 전략:
    # 해당 턴에서 쳐야하는 목적구의 위치에서 가장 가까운 홀을 찾고,
    # 목적구와 홀 사이의 라디안 값을 구한 구, 직경과 그 라디안 값을 이용해
    # 흰 공이 목적구를 치기위해 도달해야하는 충돌 위치(impact)를 직경*cos(라디안),직경 *sin(라디안) 을 이용해 구해주었다.
    # 이후, 흰 공과 충돌위치 사이의 라디안값을 구해 각도로 바꿔 반환하고, 충돌위치까지의 거리의 *0.8 정도의 힘을 반환했다.
    # 힘은 100을 넘어가서는 안되기 때문에 구한 힘이 100을 넘어갈 경우, min 함수를 이용해서 100을 이용했다.


    # 가장 가까운 홀 찾는 함수
    def findhole(target_x, target_y):
        min_dist = float('inf')
        best_hole = None

        for hole_x, hole_y in HOLES:
            dist = math.sqrt((hole_x - target_x) ** 2 + (hole_y - target_y) ** 2)
            if dist < min_dist:
                min_dist = dist
                best_hole = (hole_x, hole_y)

        return best_hole


    # 각도와 힘 구하는 함수
    def tryturn(white_x, white_y, target_x, target_y):
        # 가장 가까운 홀 찾기
        hole_x, hole_y = findhole(target_x, target_y)
        # 목적구의 라디안 구하기
        hole_radian = math.atan2((hole_y - target_y), (hole_x - target_x))
        # 충돌 위치 구하기
        impact_x = target_x - (5 * math.cos(hole_radian))
        impact_y = target_y - (5 * math.sin(hole_radian))
        dy = white_y - impact_y
        dx = white_x - impact_x
        # x,y의 변화량 순으로 넣고 나중에 180도 빼주는 식으로 코드
        # atan2의 공식상, 인자 y가 먼저와야하지만,
        # stage 돌려보니 이게 더 정확하게 나왔습니다..그래서 이렇게 수정했습니다.
        turn_radian = math.atan2(dx, dy)
        angle = math.degrees(turn_radian) % 360 - 180
        power = min(math.sqrt(dx ** 2 + dy ** 2) * 0.8, 100)

        return angle, power


    # 최종 플레이 함수
    def play_stage():
        if order == 1:
            priority = [1, 3, 5, 2, 4]

        else:
            priority = [2, 4, 5, 1, 3]


        # 흰공 위치
        white_x, white_y = balls[0][0], balls[0][1]

        # 목적구 찾기
        for i in priority:
            if balls[i][0] != -1 and balls[i][1] != -1:
                target_x, target_y = balls[i][0], balls[i][1]
                break

        angle, power = tryturn(white_x, white_y, target_x, target_y)

        return angle, power


    # 코드 실행
    angle, power = play_stage()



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