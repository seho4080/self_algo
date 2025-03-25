import sys
sys.stdin = open("input.txt")

# 학생 수 N
# 비교 횟수 M

N, M = map(int, input().split())

graph = []

for _ in range(M):
    graph.append(list(map(int, input().split())))

# disjoint set?
# 일단 부모를 만들어줘?
# 계층이 필요함
# 계층 순서 대로 프린트하면 되잖아
# 다 자기 자신을 부모로 가지고 있어 
# 그러다가 이제 graph를 보고 부모를 갱신하면 해결됨? 안됨;; 
# 음 1 3, 2 3, 1 2 이렇게 들어오면 어떻게 해요?
# 아니면 2,3 1,3 1,2 // 1,2 2,3 1,3 
# 1 2 1 -> 1 2 2 -> 1 1 2 ? 
# 1 2 2 -> 1 2 1 -> 1 1 1 ? 1
# 1 1 3 -> 1 1 2  -> 1 1 1 -> ?
# 시간 초과 난다매 ~ 안 나?
# 전에 들었던 거 기억 
comfirm_line = [[] for _ in range(N+1)] # 몇 번 비교 했는지
forward_graph = [[] for _ in range(N+1)]   # 정방향: a->b (a<b)
backward_graph = [[] for _ in range(N+1)]  # 역방향: b->a (b>a)
visited = [[False] for _ in range(N+1)] # 위치 완전 확정 된 곳 표기

print(comfirm_line)

for gra in graph:
    taller , smaller = gra[0], gra[1]
    comfirm_line[smaller]+=1
    comfirm_line[taller]+=1
    forward_graph[smaller].append(taller)
    backward_graph[taller].append(smaller)
    
for s in range(N+1):
    # 이 조건 통과하면 순서가 정해지긴함, 어딘지는 모름
    if comfirm_line[s] == N-1:
        visited[s] = True


for i in range(N+1):
    if visited[i]:
        # 순서
        N - forward_graph[i]

# 순서가 안정해졌는데 정할 수 있는 것들 
