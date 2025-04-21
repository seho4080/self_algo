# 90도씩 밖에 움직이지 못함 시작은 오른쪽으로 시작
# dircetions = [(0, 1), (1, 0), (0, -1), (-1, 0) ]

# 현재 내 위치랑 안맞으면 방향을 바꿈 
# 방향을 바꾸는 방법은 방향을 바꾸고 한칸을 앞으로 가는 것 

# 내 현재 위치를 바꿔야 한다. 
# x, y 좌표를 비교하고 안 맞으면 이동을 해야할 것 같음  
# cx,cy
# 방향이랑 좌표를 보고 해야 할 것 같음 

# 어떤 줄에 있으면 방향에 따라 몇 번 돌아가는지 바로 알 수 있을 것 같음
# 사과는 순서에 맞게 가야하니까 순서에 맞는 위치를 index로 파악하면 될 것 같음 

# 내가 행을 가로지를 때와 열을 가로 자를 때를 나눠서 생각을 해봐야함

# CASE를 나눠서 앞으로 갈때 애플이 어디에 있나를 봐야함 
# 나는 항상 앞으로만 간다고 가정하고 나를 기준으로 방향을 보면 될 듯
# 오른쪽에 있는경우 왼쪽에 있는 경우 직선거리에 있는 경우 3가지 경우가 있겠다 
# 근데 현재 내 위치에 따라 왼쪽 혹은 오른쪽에 있지 않은 경우가 있다. 
# 오른쪽에 있고 나랑 같은 열에 있는 경우 오른쪽에 있고 나보다 앞 행에 있는 경우 오른쪽에 있고 나보다 낮은 행에 있는 경우 

# 방향이 4가지가 있으니까 
# 내 방향을 기준으로 좌표를 판단할거임
# 아래로 간다 하면은 아래로 가는 기준으로 오른쪽, 왼쪽 케이스 나눠서 처리하고 
# 오른쪽으로 간다하면 오른쪽으로 가는 기준으로 오른쪽, 왼쪽 케이스 나눠서 처리하고

# 방향마다 6개의 케이스가 존재

# 일단 아래쪽으로 간다 치면
# 아래 기준으로 cy > apple_y 이고 cx > apple_x 이면 방향은 뭐고 다른 건 뭐다 방향은 위쪽이고 방향은 2번 바꿔야함
# 아래 기준으로 cy > apple_y 이고 cx <= apple_x 이면 방향은 뭐고 다른 건 뭐다 방향은 왼쪽이고 방향은 1번 바꿔야함
# 아래 기준으로 cy < apple_y 이고 cx > apple_x 이면 방향은 뭐고 다른 건 뭐다 방향은 오른쪽 방향은 3번 바꿔야함
# 아래 기준으로 cy < apple_y 이고 cx <= apple_x 이면 방향은 뭐고 다른 건 뭐다 방향은 오른쪽이고 방향은 3번 바꿔야함
# 아래 기준으로 cy == apple_y이고 cx < apple_x 이면 방향 안바뀌고 방향도 안바꿈
# 아래 기준으로 cy == apple_y이고 cx > apple_x 이면 방향은 오른쪽  방향은 3번 바꿔야함

# 위쪽으로 간다 치면 
# cy > apple_y 이고 cx > apple_x
# cy > apple_y 이고 cx > apple_x
# cy < apple_y 이고 cx > apple_x
# cy < apple_y 이고 cx > apple_x
# cy < apple_y 이고 cx > apple_x


# 오른쪽 기준 가야할 방향 정리 
# cx < apple_x 면 
# cx < apple_x 면 

# cy < apple_y 면 
# cy < apple_y 면 

# cx == apple_x 면
# cx == apple_x 면

#왼쪽 기준 가야할 방향 정리 
# 오른쪽 기준 가야할 방향 정리 
# cx < apple_x 면 
# cx < apple_x 면 

# cy < apple_y 면 
# cy < apple_y 면 

# cy == apple_y 면
# cy == apple_y 면
import sys

sys.stdin = open("A11.txt")
input = sys.stdin.readline

def min_change(start, direction,apples,count):
    cx, cy = start
    while apples:
        idx, apple_x, apple_y = apples.pop(0)
        # print(cx,cy)
        # print(apple_x,apple_y)
        if direction == 0:
            if apple_x > cx and apple_y >=cy:
                direction = (direction+1)%4
                count+=1
                cx, cy = apple_x, apple_y
            elif apple_x >cx and apple_y<cy:
                direction = (direction+2)%4
                count+=2
                cx, cy = apple_x, apple_y
            elif apple_x==cx and apple_y >cy:
                cx, cy = apple_x, apple_y
            elif apple_x ==cx and apple_y < cy:
                direction = (direction+3)%4
                count+=3
                cx, cy = apple_x, apple_y
            elif apple_x <cx and apple_y==cy :
                direction = (direction+4)%4
                count+=4
                cx, cy = apple_x, apple_y
            else:
                direction = (direction+3)%4
                count+=3
                cx, cy = apple_x, apple_y

        elif direction == 1:
            if apple_x >= cx and apple_y <cy:
                direction = (direction+1)%4
                count += 1
                cx, cy = apple_x, apple_y
            elif apple_x < cx and apple_y<cy:
                direction = (direction+2)%4
                count+=2
                cx, cy = apple_x, apple_y

            elif apple_y==cy and apple_x >cx:
                cx, cy = apple_x, apple_y

            elif apple_y ==cy and apple_x < cx:
                direction = (direction+3)%4
                count+=3
                cx, cy = apple_x, apple_y

            elif apple_y <cy and apple_x==cx :
                direction = (direction+4)%4
                count+=4
                cx, cy = apple_x, apple_y
            else:
                direction = (direction+3)%4
                count+=3
                cx, cy = apple_x, apple_y

        elif direction == 2:
            if apple_x < cx and apple_y >=cy:
                direction = (direction+1)%4
                count += 1
                cx, cy = apple_x, apple_y
            elif apple_x < cx and apple_y<cy:
                direction = (direction+2)%4
                count+=2
                cx, cy = apple_x, apple_y

            elif apple_x==cx and apple_y <cy:
                cx, cy = apple_x, apple_y

            elif apple_x ==cx and apple_y > cy:
                direction = (direction+3)%4
                count+=3
                cx, cy = apple_x, apple_y

            elif apple_x >cx and apple_y==cy :
                direction = (direction+4)%4
                count+=4
                cx, cy = apple_x, apple_y
            else:
                direction = (direction+3)%4
                count+=3
                cx, cy = apple_x, apple_y
        elif direction == 3:
            if apple_y > cy and apple_x <cx:
                direction = (direction+1)%4
                count += 1
                cx, cy = apple_x, apple_y
            elif apple_y > cy and apple_x > cx:
                direction = (direction+2)%4
                count+=2
                cx, cy = apple_x, apple_y

            elif apple_y==cy and apple_x < cx:
                cx, cy = apple_x, apple_y

            elif apple_y ==cy and apple_x > cx:
                direction = (direction+3)%4
                count+=3
                cx, cy = apple_x, apple_y
            elif apple_y <cy and apple_x==cx :
                direction = (direction+4)%4
                count+=4
                cx, cy = apple_x, apple_y
            else:
                direction = (direction+3)%4
                count+=3
                cx, cy = apple_x, apple_y
        # print(count)

    return count

# 오른쪽 , 아래, 왼쪽, 위쪽
dircetions =[0,1,2,3]
# 시작 방향
direction = 0


# count = 0

T = int(input())
for tc in range(1,T+1):
    N = int(input())
    start_map =[list(map(int, input().split())) for _ in range(N)]
    apples = []
    for i in range(N):
        for j in range(N):
            if start_map[i][j]!=0:
                apples.append(( start_map[i][j],i,j))
    apples.sort()
    # print(apples)
    # 방향을 바꾼 횟수
    count = 0
    count = min_change((0,0),direction,apples,count)

    print(f'#{tc} {count}')