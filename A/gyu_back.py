import socket
from collections import deque

HOST = '127.0.0.1'
PORT = 8747

# 입력 데이터 분류
char_to_int = {'U': 0, 'R': 1, 'D': 2, 'L': 3}
map_data = [[]]  # 맵 정보. 예) map_data[0][1] - [0, 1]의 지형/지물
allies = {}  # 아군 정보. 예) allies['A'] - 플레이어 본인의 정보
enemies = {}  # 적군 정보. 예) enemies['X'] - 적 포탑의 정보
codes = []  # 주어진 암호문. 예) codes[0] - 첫 번째 암호문

sock = socket.socket()

def init(nickname) -> str:
    try:
        print(f'[STATUS] Trying to connect to {HOST}:{PORT}')
        sock.connect((HOST, PORT))
        print('[STATUS] Connected')
        init_command = f'INIT {nickname}' 

        return submit(init_command)

    except Exception as e:
        print('[ERROR] Failed to connect. Please check if Battle SSAFY is waiting for connection.')
        print(e)

def submit(string_to_send) -> str:
    try:
        sock.send((string_to_send + ' ').encode('utf-8'))

        return receive()
        
    except Exception as e:
        print('[ERROR] Failed to connect. Please check if Battle SSAFY is waiting for connection.')

    return None

def receive() -> str:
    try:
        game_data = (sock.recv(1024)).decode()

        if int(game_data[0]) > 0:
            return game_data
            
        close()
    except Exception as e:
        print('[ERROR] Failed to connect. Please check if Battle SSAFY is waiting for connection.')

def close():
    try:
        if sock is not None: sock.close()
        print('[STATUS] Connection closed')
    
    except Exception as e:
        print('[ERROR] Network connection has been corrupted.')

# 입력 데이터를 파싱하여 변수에 저장
def parse_data(game_data):
    # 입력 데이터를 행으로 나누기
    game_data_rows = game_data.split('\n')
    row_index = 0

    # 첫 번째 행 데이터 읽기
    header = game_data_rows[row_index].split(' ')
    map_height = int(header[0])  # 맵의 세로 크기
    map_width = int(header[1])  # 맵의 가로 크기
    num_of_allies = int(header[2])  # 아군의 수
    num_of_enemies = int(header[3])  # 적군의 수
    num_of_codes = int(header[4])  # 암호문의 수
    row_index += 1

    # 기존의 맵 정보를 초기화하고 다시 읽어오기
    map_data.clear()
    map_data.extend([[ '' for c in range(map_width)] for r in range(map_height)])
    for i in range(0, map_height):
        col = game_data_rows[row_index + i].split(' ')
        for j in range(0, map_width):
            map_data[i][j] = col[j]
    row_index += map_height

    # 기존의 아군 정보를 초기화하고 다시 읽어오기
    allies.clear()
    for i in range(row_index, row_index + num_of_allies):
        ally = game_data_rows[i].split(' ')
        ally_name = ally.pop(0)
        allies[ally_name] = ally
    row_index += num_of_allies

    # 기존의 적군 정보를 초기화하고 다시 읽어오기
    enemies.clear()
    for i in range(row_index, row_index + num_of_enemies):
        enemy = game_data_rows[i].split(' ')
        enemy_name = enemy.pop(0)
        enemies[enemy_name] = enemy
    row_index += num_of_enemies

    # 기존의 암호문 정보를 초기화하고 다시 읽어오기
    codes.clear()
    for i in range(row_index, row_index + num_of_codes):
        codes.append(game_data_rows[i])

NICKNAME = 'Player1'
game_data = init(NICKNAME)

# while 반복문: 배틀싸피 메인 프로그램과 클라이언트(이 코드)가 데이터를 계속해서 주고받는 부분
while game_data is not None:
    # 자기 차례가 되어 받은 게임정보를 파싱
    print(f'----입력데이터----\n{game_data}\n----------------')
    parse_data(game_data)

    # 파싱한 데이터를 화면에 출력하여 확인
    print(f'\n[맵 정보] ({len(map_data)} x {len(map_data[0])})')
    for i in range(len(map_data)):
        for j in range(len(map_data[i])):
            print(f'{map_data[i][j]} ', end='')
        print()

    print(f'\n[아군 정보] (아군 수: {len(allies)})')
    for k, v in allies.items():
        if k == 'A':
            print(f'A (내 탱크) - 체력: {v[0]}, 방향: {v[1]}, 보유한 일반 포탄: {v[2]}개, 보유한 메가 포탄: {v[3]}개')
        elif k == 'H':
            print(f'H (아군 포탑) - 체력: {v[0]}')
        else:
            print(f'{k} (아군 탱크) - 체력: {v[0]}')

    print(f'\n[적군 정보] (적군 수: {len(enemies)})')
    for k, v in enemies.items():
        if k == 'X':
            print(f'X (적군 포탑) - 체력: {v[0]}')
        else:
            print(f'{k} (적군 탱크) - 체력: {v[0]}')

    print(f'\n[암호문 정보] (암호문 수: {len(codes)})')
    for i in range(len(codes)):
        print(codes[i])


    # 탱크의 동작을 결정하기 위한 알고리즘을 구현하고 원하는 커맨드를 output 변수에 담기
    # 코드 구현 예시: '아래쪽으로 전진'하되, 아래쪽이 지나갈 수 있는 길이 아니라면 '오른쪽로 전진'하라
    map_rows, map_cols = len(map_data), len(map_data[0])
    dx = [-1, 1, 0, 0]
    dy = [0, 0, -1, 1]
    dir_output = ['U', 'D', 'L', 'R']
    tank_cannot_go = ['W', 'R', 'F']
    tank_cannot_shoot = ['T', 'R', 'F']
    enemy_tank_positions = []
    enemy_turret_position = []
    available_end_positions = []

    # find_enemy_positions
    for i in range(map_rows):
        for j in range(map_cols):
            if map_data[i][j] == 'X':
                enemy_turret_position = [i, j]
            if map_data[i][j] in ('E1', 'E2', 'E3'):
                enemy_tank_positions.append((i,j))
                
    # available_end_positions
    for k in range(4):
        for l in range(1,4):
            nx = enemy_turret_position[0] + dx[k] * l
            ny = enemy_turret_position[1] + dy[k] * l
            if 0 <= nx < map_rows and 0 <= ny < map_cols:
                if map_data[nx][ny] in tank_cannot_shoot:
                    break
                available_end_positions.append((nx, ny))

    def find_enemy(x, y, tx, ty):
        for k in range(4):
            for l in range(1,4):
                nx = x + dx[k] * l
                ny = y + dy[k] * l
                # 맵을 벗어나거나
                if nx < 0 or nx >= map_rows or ny < 0 or ny >= map_cols:
                    break
                # 길을 막고 있거나
                if map_data[nx][ny] in tank_cannot_shoot:
                    break
                # 포탑을 발견
                if (nx, ny) == (tx, ty):
                    return k
        return -1

    # 메가포탄, 나무 하나 일 때는 나무를 뚫고 최단거리 탐색
    # 메가포탄 개수와 나무, 탱크 등은 아직 고려하지 않음
    def find_shortest_path(sx, sy):
        first_dir = True
        q = deque([(sx, sy, 0, 0)])
        visited = [[[False, False] for _ in range(map_cols)] for _ in range(map_rows)]
        visited[sx][sy][0] = True

        while q:
            x, y, tank_dir, tree = q.popleft()

            for k in range(4):
                nx = x + dx[k]
                ny = y + dy[k]

                if 0 <= nx < map_rows and 0 <= ny < map_cols and map_data[nx][ny] not in tank_cannot_go and not visited[nx][ny][tree]:

                    # 나무를 만나면
                    if map_data[nx][ny] == 'T':
                        # 이미 하나 꺴으면
                        if tree == 1:
                            break
                        # 하나도 안 깼으면
                        else:
                            visited[nx][ny][1] = True
                            if (nx, ny) in available_end_positions and first_dir:
                                return k
                            if (nx, ny) in available_end_positions and not first_dir:
                                return tank_dir

                            if first_dir:
                                q.append((nx, ny, k, tree+1))
                            else:
                                q.append((nx, ny, tank_dir, tree+1))
                    else:
                        visited[nx][ny][tree] = True
                        if (nx, ny) in available_end_positions and first_dir:
                            return k
                        if (nx, ny) in available_end_positions and not first_dir:
                            return tank_dir

                        if first_dir:
                            q.append((nx, ny, k, tree))
                        else:
                            q.append((nx, ny, tank_dir, tree))
            first_dir = False   # 처음 이동의 dir을 저장하기 위한 변수

        return -1

    my_position = [-1, -1]
    for i in range(map_rows):
        for j in range(map_cols):
            if map_data[i][j] == 'A':
                my_position[0] = i
                my_position[1] = j
                break
        if my_position[0] > 0: break


    # turret 이 있으면 발사
    is_enemy_turret = find_enemy(my_position[0], my_position[1], enemy_turret_position[0], enemy_turret_position[1])
    if is_enemy_turret > -1:
        output = dir_output[is_enemy_turret] + ' ' + 'F'

    else:
        # 짧은 path로 이동
        dir_togo = find_shortest_path(my_position[0], my_position[1])
        print('#' * 50)
        print(dir_togo)
        if dir_togo > -1:
            output = dir_output[dir_togo] + ' ' + 'A'

            # 나무가 있다면 메가포탄 사용
            for k in range(1, 4):
                if map_data[my_position[0] + dx[dir_togo]][my_position[1] + dy[dir_togo]] == 'T':
                    output = dir_output[dir_togo] + ' ' + 'M F'
                    break

        else:
            # default output
            output = ''
            for k in range(4):
                nx = my_position[0] + dx[k]
                ny = my_position[1] + dy[k]
                if 0 <= nx < map_rows and 0 <= ny < map_cols:
                    output = dir_output[k] + ' ' + 'A'
                    break

    # while 문의 끝에는 다음 코드가 필수로 존재하여야 함
    # output에 담긴 값은 submit 함수를 통해 배틀싸피 메인 프로그램에 전달
    game_data = submit(output)


# 반복문을 빠져나왔을 때 배틀싸피 메인 프로그램과의 연결을 완전히 해제하기 위해 close 함수 호출
close()