import sys

sys.stdin = open("input.txt")


def find(parent, x):
    if parent[x] != x:
        parent[x] = find(parent, parent[x])
    return parent[x]


def union(parent, rank, x, y):
    xroot = find(parent, x)
    yroot = find(parent, y)

    if xroot == yroot:
        return

    if rank[xroot] < rank[yroot]:
        parent[xroot] = yroot
    elif rank[xroot] > rank[yroot]:
        parent[yroot] = xroot
    else:
        parent[yroot] = xroot
        rank[xroot] += 1


T = int(input())
for tc in range(1, T + 1):
    # 노드(정점) 갯수 V, 간선 갯수 E
    V, E = map(int, input().split())

    edges = []
    for _ in range(E):
        u, v, w = map(int, input().split())
        edges.append((w, u, v))  # 가중치 기준 정렬을 위해 (w, u, v) 형태로 저장

    # 가중치 오름차순 정렬
    edges.sort()

    # Union-Find 초기화
    parent = [i for i in range(V)]
    rank = [0] * V

    total_w = 0
    edge_count = 0

    # Kruskal 알고리즘 진행
    for w, u, v in edges:
        if find(parent, u) != find(parent, v):
            union(parent, rank, u, v)
            total_w += w
            edge_count += 1
            if edge_count == V - 1:
                break

    print(f'#{tc} {total_w}')
