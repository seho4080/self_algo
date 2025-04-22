N, M = map(int, input().split())

set_prices = []
individual_prices = []

for _ in range(M):
    set_price, individual_price = map(int, input().split())
    set_prices.append(set_price)
    individual_prices.append(individual_price)

min_set = min(set_prices)
min_indi = min(individual_prices)

# 전략 1: 전부 세트만 (남는 것도 세트로 포함)
cost_all_sets = ((N + 5) // 6) * min_set
# 전략 2: 세트 + 낱개 혼합
cost_mixed = (N // 6) * min_set + (N % 6) * min_indi
# 전략 3: 전부 낱개만
cost_all_indi = N * min_indi

# 최소값 계산
print(min(cost_all_sets, cost_mixed, cost_all_indi))