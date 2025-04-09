from collections import deque

N, K = map(int, input().split())

q = deque(range(1, N + 1))
result = []

while q:
    q.rotate(-(K - 1))  # 왼쪽으로 K-1번 회전 (효율적)
    result.append(q.popleft())

print("<" + ", ".join(map(str, result)) + ">")