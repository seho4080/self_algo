from itertools import combinations
from functools import reduce
from operator import mul

num_list = list(map(int, input().split()))

# 소인수분해
prime_factorization = [[] for _ in range(len(num_list))]
for j in range(len(num_list)):
    i = 2
    while i * i <= num_list[j]:
        while num_list[j] % i == 0:
            prime_factorization[j].append(i)
            num_list[j] //= i
        i += 1
    if num_list[j] > 1:
        prime_factorization[j].append(num_list[j])

# 5C3 조합 중 곱이 최소인 경우 찾기 
min_product = float('inf')
for comb in combinations(prime_factorization, 3):
    merged = []
    for factors in comb:
        merged.extend(factors)
    if merged:  # 소인수가 있는 경우
        product = reduce(mul, merged, 1)
    else:
        product = 1  # 소인수 없는 경우 (예: 1)
    min_product = min(min_product, product)

print(min_product)
