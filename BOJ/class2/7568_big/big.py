# 2 <= N <= 50

# 1. 키로 먼저 비교 
# 2. 몸무게도 크면 내가 너보다 크다. 
# 3. 키는 큰데 몸무게는 적다? 그럼 순위를 같게

N = int(input())

height_list=[]
weight_list=[]
for _ in range(N):
    height , weight = map(int, input().split())
    height_list.append(height)
    weight_list.append(weight)
# 키도 작고 몸무게도 작아야 등수가 떨어짐 아니면 그냥 유지

rank = [1 for _ in range(N)]


for i in range(N):
    for j in range(N):
        if  height_list[j] > height_list[i] and weight_list[j] > weight_list[i]:
            # print(i, j)
            rank[i]+=1 
print(" ".join(map(str, rank)))