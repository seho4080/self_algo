import sys
from collections import deque
import heapq, math
sys.stdin = open("input.txt")

T = int(input())


# 교안

def dijkstra(graph, start):
    distances = {str(v): math.inf for v in range(N+1)}
    distances[start] = 0
    min_heap = []
    heapq.heappush(min_heap, [0, start])

    while min_heap:
        current_distance, current_vertex = heapq.heappop(min_heap)

        if distances[current_vertex] < current_distance: continue

        for adjacent, weight in graph.get(current_vertex, {}).items():

            distance = current_distance + weight
            # print(type(distance))
            # print(graph)
            # print(distances)

            if distance < distances[adjacent]:
                distances[adjacent] = distance
                heapq.heappush(min_heap, [distance, adjacent])
    return distances



for tc in range(1, T+1):
    # N, E
    N, E = map(int, input().split())

    graph = {}  # 최종 그래프

    # 간선 추가
    for _ in range(E):
        start, end, cost = map(int, input().split())
        start, end = str(start), str(end)  # 문자열 변환

        if start not in graph:
            graph[start] = {}  # 시작 노드가 없으면 초기화

        graph[start][end] = cost  # 가중치 추가
    start = '0'
    res = dijkstra(graph, start)

    print(f'#{tc} {res[str(N)]}')