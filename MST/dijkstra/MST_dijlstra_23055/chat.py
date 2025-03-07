import sys
import heapq
import math
from collections import defaultdict

sys.stdin = open("input.txt")

T = int(input())

def dijkstra(graph, start):
    distances = {v: math.inf for v in range(N+1)}  # 정수형 키 사용
    distances[start] = 0
    min_heap = []
    heapq.heappush(min_heap, [0, start])

    while min_heap:
        current_distance, current_vertex = heapq.heappop(min_heap)

        if distances[current_vertex] < current_distance:
            continue

        for adjacent, weight in graph[current_vertex]:  # 정수형 키 그대로 사용
            distance = current_distance + weight

            if distance < distances[adjacent]:
                distances[adjacent] = distance
                heapq.heappush(min_heap, [distance, adjacent])
            print(distances)
    return distances

for tc in range(1, T+1):
    # N: 노드 개수, E: 간선 개수
    N, E = map(int, input().split())

    graph = defaultdict(list)  # ✅ 정수형 키를 사용하여 defaultdict(list)로 저장

    for _ in range(E):
        start, end, cost = map(int, input().split())  # ✅ 정수형 그대로 사용
        graph[start].append((end, cost))  # ✅ 튜플 형태로 저장
    print(graph)
    start = 0  # ✅ 시작 노드도 정수형으로 설정
    res = dijkstra(graph, start)

    # ✅ 다익스트라 결과에서 N번 노드까지 최단 거리 출력 (정수형 키 그대로 사용)
    print(res)
    print(f'#{tc} {res.get(N, "Unreachable")}')
