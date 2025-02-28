import sys
sys.stdin = open("input.txt")


# N은 물품 수
# K는 배낭에 넣을 수 있는 최대 무게
N, K = map(int, input().split())

back_pack = []

for _ in range(N):
    back_pack.append(tuple(map(int, input().split())))

max_val = [0]*(K+1)

# 무게, 가치
# 6     13
# 4     8
# 3     6
# 5     12
for pack in back_pack:
    w, v = pack
    for i in range(K, w-1, -1):
        max_val[i] = max(max_val[i], max_val[i-w]+v)

print(max(max_val))

