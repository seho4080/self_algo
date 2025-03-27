import sys
from collections import deque

input = sys.stdin.readline
N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
indegree = [0] * (N + 1)

# 방향 그래프 구성 및 진입차수 계산
# 작은애 뒤에 큰애가 있음
for _ in range(M):
    A, B = map(int, input().split())
    graph[A].append(B)
    indegree[B] += 1

# 진입차수가 0인 노드를 큐에 추가
# 작은애들 먼저 뺴기
q = deque()
for i in range(1, N + 1):
    if indegree[i] == 0:
        q.append(i)

result = []
while q:
    cur = q.popleft()
    result.append(cur)
    # 현재 노드와 연결된 노드들의 진입차수를 1씩 감소
    # 작은 애 다음에 서는 큰 애 뺴주기
    for nxt in graph[cur]:
        indegree[nxt] -= 1
        if indegree[nxt] == 0:
            q.append(nxt)

# 결과 출력
print(" ".join(map(str, result)))