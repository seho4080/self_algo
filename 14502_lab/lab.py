import sys
sys.stdin = open("sample1.txt")
from collections import deque

T = int(input())

# 벽은 3개 세워야함
# 바이러스는 1씩 상하좌우 퍼짐
# 바이러스 시작점은 2 벽은 1로 표현

# 2. 바이러스 퍼트리기 (BFS)
directions =[(1,0),(-1,0),(0,-1),(0,1)]
def spread_virus(starts, lab):
    queue = deque()
    for start in starts:
        queue.append(start)

    while queue:
        row, col = queue.popleft()
        for dx, dy in directions:
            nrow = row + dx
            ncol = col + dy
            if 0<=nrow<N and 0<=ncol<M and lab[nrow][ncol]==0 :
            # if 0<=nrow<N and 0<=ncol<M and lab[nrow][ncol]!=1 and lab[nrow][ncol]!=2 :
                lab[nrow][ncol]=2
                queue.append((nrow,ncol))

    # 3. lab 돌면서 안전영역 갯수 세기
    # 2차원 리스트에서 0의 개수를 올바르게 계산
    return sum(row.count(0) for row in lab)
    # return lab.count(0)


def bulid_col(can_build, build, length, start):
    global lab
    # 고른 기둥 3개 세우기
    # 기둥 3개 선택하는 조합을 만듬 -> 기둥 세움

    if len(build)==3:
        for x,y in build:
            lab[x][y]=1
        return 

    for i in range(start, len(can_build)):
        build.append(can_build[i])
        bulid_col(can_build, build, len(build), i+1)


for i in range(1,T+1):
    N, M= map(int, input().split())
    lab = []
    for _ in range(N):
        lab.append(list(map(int,input().split())))
    # 0 모음집
    can_build =[]
    # 바이러스 시작 좌표
    virus_start =[]
    for i in range(N):
        for j in range(M):
            if lab[i][j]==0:
                can_build.append((i,j))
            if lab[i][j]==2:
                virus_start.append((i,j))
    # print(len(can_build))
    # print(can_build)
    print(virus_start)
    
    
    # 1. 기둥세우기 (DFS)
    # 기둥 3개 선택하는 조합을 만듬 -> 기둥 세움    
    # 2. 바이러스 퍼트리기 (BFS)
    # 3. lab 돌면서 안전영역 갯수 세기
    # 기둥세우기 -> 바이러스 돌기 -> 기둥없애기 -> 다음 기둥세우기-> 바이러스돌기 .....
