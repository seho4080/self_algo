import heapq
import sys
sys.stdin = open("input.txt")


def dijkstra(graph, start):
    n = len(graph)-1
    distance = [float('inf')] * (n+1)
    distance[start]=0
    heap = [(0, start)]

    while heap:
        current_dist, current_node = heapq.heappop(heap)

        if current_dist > distance[current_node]:
            continue

        for adjacent, weight in graph[current_node]:
            cost = current_dist + weight
            if cost < distance[adjacent]:
                distance[adjacent] = cost 
                heapq.heappush(heap, (cost,adjacent))

    return distance


N = int(input())
M = int(input())
graph = {}
for _ in range (M):
    start, end, cost = map(int,input().split())
    if start not in graph:
        graph[start] = []
    graph[start].append((end,cost))
print(graph)
start, end = map(int, input().split())
print(start,end)

print(dijkstra(graph, start))

 
