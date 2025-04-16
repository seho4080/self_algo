from collections import deque

def manhattan_dist(p1, p2):
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

T = int(input())
for _ in range(T):
    n = int(input())  # 편의점 개수
    positions = [tuple(map(int, input().split())) for _ in range(n + 2)]

    start = positions[0]
    end = positions[-1]
    convinis = positions[1:-1]

    visited = [False] * (n + 2)
    queue = deque()
    queue.append(start)

    while queue:
        current = queue.popleft()

        if manhattan_dist(current, end) <= 1000:
            print("happy")
            break

        for i in range(1, n + 1):  # 편의점만 순회
            if not visited[i] and manhattan_dist(current, positions[i]) <= 1000:
                visited[i] = True
                queue.append(positions[i])
    else:
        print("sad")
