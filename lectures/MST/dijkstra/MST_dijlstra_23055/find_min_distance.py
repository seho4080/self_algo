import sys
from collections import deque
import heapq
sys.stdin = open("input.txt")

import heapq

T = int(input())


# 우선순위 queue를 쓰는게 dijkstra
# queue를 쓰는게 bfs
# bellman-ford가 사이클 체크 -> 음수 방지용?
# floyd-warshall -> 모든 간선 돌아?? 뭔데

def find_min_cost(e_list, start, end_point):
    global min_cost
    temp_cost = 0
    N = len(e_list)
    queue = deque()
    for i in range(N):
        if e_list[i] == start:
            queue.append(e_list[i])

    while queue:
        start, end, cost = queue.popleft()


        temp_cost += cost
        if end != end_point:
            queue.appendleft(e_list, end_point, end)





for tc in range(1, T+1):
    # N, E
    N, E = map(int, input().split())
    # 간선 모음집
    E_list = []

    # 간선 추가
    for _ in range(E):
        # temp={}
        # start, end, cost = map(int, input().split())
        # temp[start] = {end : cost}
        # E_list.append(temp)
        E_list.append(tuple(map(int,input().split())))
    print(E_list)
    # 최솟값
    min_cost = 9999999
    find_min_cost(E_list, 0, N)



    print(f'#{tc} {min_cost}')