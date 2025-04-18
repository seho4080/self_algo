import socket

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

NICKNAME = ''
game_data = init(NICKNAME)

directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]
from collections import deque
# start는 x,y, count, breakpoint가 있는 튜플 
# end는 x,y 만 있는 튜플
def bfs(start, end, visited):
    prev = [ [[None]*2 for _ in range(len(map_data[0]))] for _ in range(len(map_data))]
    q = deque()
    q.append(start)
    while q:
        cx, cy, count, breakpoint = q.popleft()
        # 최적경로를 찾았으면
        if cx == end[0] and cy == end[1]:
            result = []
            bex = cx
            bey = cy
            while prev[bex][bey][breakpoint] is not None:
                temp = prev[bex][bey][breakpoint]
                result.append((temp[0],temp[1],temp[2]))
                bex, bey, breakpoint = temp
                result.reverse()
            # 다음으로 갈 한칸만 반환
            return result[0]

        for dx, dy in directions:
            nx = cx + dx
            ny = cy + dy
            if 0<=nx<len(map_data) and 0<= ny <len(map_data[0]): 
                if map_data[nx][ny] == 'G' and not visited[nx][ny][breakpoint] :
                    q.append((nx,ny,count+1,breakpoint))
                    visited[nx][ny][breakpoint] = True
                    prev[nx][ny][breakpoint] = (cx, cy, breakpoint)
                elif map_data[nx][ny] == 'T' and breakpoint == 0 and not visited[nx][ny][1]:
                    q.append((nx,ny,count+1,breakpoint+1))
                    visited[nx][ny][1] = True
                    prev[nx][ny][1] = (cx, cy, breakpoint)

    # 경로를 못찾았으면
    return "U A"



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

    output = 'A'  # 알고리즘에 의해 커맨드를 결정하기 전 임시로 A 지정

    my_position = [-1, -1]
    end = [-1,-1]
    enemy_position = []
    for i in range(len(map_data)):
        for j in range(len(map_data[0])):
            if map_data[i][j] == 'A':
                my_position[0] = i
                my_position[1] = j

            elif map_data[i][j] =='X':
                end[0] = i
                end[1] = j
 
    visited = [[[False]*2 for _ in range(len(map_data[0]))] for _ in range(len(map_data))]
    start = (my_position[0], my_position[1], 0, 0)
    # if len(enemies)>1:
        # end = (enemy_position[1][0], enemy_position[1][1])
    # else:
        # end = (enemy_position[0], enemy_position[1])
    
    next = bfs( start, end, visited )
    # char_to_int = {'U': 0, 'R': 1, 'D': 2, 'L': 3}
    if my_position[0]-next[0]==1:
        output = 'U A'
        face = 'U'
    if my_position[0]-next[0]==-1:
        output = 'D A'
        face = 'D'
    if my_position[1]-next[1]==1:
        output = 'L A'
        face = 'L'
    if my_position[1]-next[1]==-1:
        output = 'R A'
        face = 'R'

    # 적 발견 시 포탄 발사 
    # break_point 가 1일 때는 앞에 장애물이 있으면 쏴야함 
    if next[2]==1:
        # 장애물이 T가 있는 경우 걍 일단 쏴야 함 
        
        # 장애물이 없고 적 포탑이 가까운 경우
        if my_position[1]-end[1]<3 and my_position[0]-end[0]==0:
            output = "R F"        
        # 같은 열일 때
        # 거리 3이하이고 사이에 아무것도 없으면 발포
        if my_position[0]-end[0]<3 and my_position[1]-end[1]==0:
            output = "U F"
    else:
        # 적포탑 위치랑 내 위치랑 비교
        # 같은 행일 때
        # 거리 3 이하이고 사이에 아무것도 없으면 발포 
        if my_position[1]-end[1]<3 and my_position[0]-end[0]==0:
            output = "R F"        
        # 같은 열일 때
        # 거리 3이하이고 사이에 아무것도 없으면 발포
        if my_position[0]-end[0]<3 and my_position[1]-end[1]==0:
            output = "U F"


    # while 문의 끝에는 다음 코드가 필수로 존재하여야 함
    # output에 담긴 값은 submit 함수를 통해 배틀싸피 메인 프로그램에 전달
    game_data = submit(output)


# 반복문을 빠져나왔을 때 배틀싸피 메인 프로그램과의 연결을 완전히 해제하기 위해 close 함수 호출
close()