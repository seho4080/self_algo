def knap(index, current_size):
    # 기저 조건: 모든 상품을 고려했을 때
    if index == len(product):
        return 0
    # 이미 계산한 상태면 그대로 반환
    if (index, current_size) in memo:
        return memo[(index, current_size)]

    # 현재 상품을 선택하지 않는 경우
    skip = knap(index + 1, current_size)

    # 현재 상품을 선택하는 경우 (용량 초과하지 않을 때)
    take = 0
    if current_size + product[index][0] <= N:
        take = product[index][1] + knap(index + 1, current_size + product[index][0])

    memo[(index, current_size)] = max(skip, take)
    return memo[(index, current_size)]


# 입력 부분
T = int(input())
for tc in range(1, T + 1):
    N, M = map(int, input().split())
    product = [list(map(int, input().split())) for _ in range(M)]

    memo = {}
    result = knap(0, 0)
    print(f'#{tc} {result}')

######################################################################################

T = int(input())
for tc in range(1, T + 1):
    N, M = map(int, input().split())
    product = [list(map(int, input().split())) for _ in range(M)]

    # dp[w]: 현재까지 고려한 상품들로 용량 w에서 얻을 수 있는 최대 가치
    dp = [0] * (N + 1)

    # 각 상품에 대해 역순으로 업데이트 (0/1 배낭 문제 표준 알고리즘)
    for size, value in product:
        for w in range(N, size - 1, -1):
            dp[w] = max(dp[w], dp[w - size] + value)

    print(f'#{tc} {dp[N]}')
