from collections import deque

# 상우하좌 순
dx = [-1,0,1,0]
dy = [0,1,0,-1]
def bfs(x,y):
    visit = [[-1]*m for _ in range(n)]
    avail_path = []
    q = deque()
    visit[x][y] = 0
    q.append((x,y,avail_path))
    while q:
        x,y,path = q.popleft()
        # 만약 포탑에 도착할 수 있다면 바로 지나온 경로 반환 해줘서 끝내기
        if map_data[x][y] == 'X':
            return path
        # 4방향으로 이동가능 한지 확인
        for i in range(4):
            nx,ny = x+dx[i], y+dy[i]

            # 만약 범위를 벗어나면 패스
            if nx<0 or nx >= n or ny <0 or ny >= m :
                continue
            #  갈수 없는 지형(물,바위,암호해독, 적의 전차, 나무) 지형이거나 이미 방문한 경우도 패스
            if map_data[nx][ny] in ['R','W','F','T','E1'] or visit[nx][ny] != -1:
                continue
            # 이제 다 갈수있는 곳이죠?
            visit[nx][ny] = visit[x][y] + 1
            q.append((nx,ny,path+[(nx,ny)]))

######## while문 안에 작성할 코드 #########
potan_cnt, mega_cnt = 1,1
flag =0
# 포탄을 쏜다고 칠때
for d in range(4):
    check = ['G','G','G']
    for mul in range(1,4):
        nx = my_location[0] + dx[d]*mul
        ny = my_location[1] + dy[d]*mul

        # 범위안에 있으면 갱신해줌
        if 0<=nx<n and 0<=ny<m :
            check[mul-1] = map_data[nx][ny]

    # 이제 체크 배열 확인해서 쏠수 있는 경우의 수만 쏴주기 ['X',_,_ ] ['G','X',_ ] ['T','X', _ ] ['W','X', _ ] ['G','T','X'] ['G','G','X'] , ['T','G','X'] # 추가로 포탑앞에 적있을때도 쏴도 될듯
    if (check[0] == 'X') or (check[0]=='G' and check[1]=='X') or (check[0]=='T' and check[1]=='X') or (check[0]=='W' and check[1]=='X') or (check == ['G','T','X']) or (check == ['G','G','X']) or (check == ['T','G','X']):
        # 포탄이 있다면 쏘기 , 일반 포탄과 메가 포탄이 존재
        if potan_cnt >= 1:
            flag = 1
            if d == 0:
                output = 'U F'
            elif d ==1:
                output = 'R F'
            elif d ==2:
                output = 'D F'
            else:
                output = 'L F'

        elif mega_cnt >= 1:
            flag = 1
            if d == 0:
                output = 'U F M'
            elif d ==1:
                output = 'R F M'
            elif d ==2:
                output = 'D F M'
            else:
                output = 'L F M'

# 포탄을 못쳐서 이동하는 경우
if flag == 0:
    path = bfs(my_location[0],my_location[1])
    if len(path) ==0:
        output = 'S'       # 차가 앞에있는데 움직일공간이없을때? 피할때까지 기다리거나 아님 저기 체크배열에서 탱크포함해서 쏘거나 ㅇㅇ 돌려보고 판단
    else:
        nx,ny = path[0]
        #상칸으로 가야하는 경우
        if nx<my_location[0] and ny == my_location[1]:
            output = 'U A'
        # 우칸으로 가야하는 경우
        elif nx == my_location[0] and ny > my_location[1]:
            output = 'R A'
        elif nx > my_location[0] and ny == my_location[1]:
            output = 'D A'
        else:
            output = 'L A'

# 이제 체크 배열 확인해서 쏠수 있는 경우의 수만 쏴주기 ['X',, ] ['G','X',_ ] ['T','X', _ ] ['W','X', _ ] ['G','T','X'] ['G','G','X'] , ['T','G','X'] # 추가로 포탑앞에 적있을때도 쏴도 될듯
if (check[0] == 'X') or (check[0]=='G' and check[1]=='X') or (check[0]=='T' and check[1]=='X') or (check[0]=='W' and check[1]=='X') or (check == ['G','T','X']) or (check == ['G','G','X']) or (check == ['T','G','X']):
    # 포탄이 있다면 쏘기 , 일반 포탄과 메가 포탄이 존재