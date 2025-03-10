import sys
sys.stdin = open("input.txt")

T = int(input())


for tc in range(1, T+1):
    # N은 박스 크기
    # M은 상품 갯수
    # N, M = map(int, input().split())
    # # product = [[]]*N
    # product = [[] for _ in range(N)]
    # for _ in range(M):
    #     # product.append(list(map(int, input().split())))
    #     size , price = map(int, input().split())
    #     product[size].append(price)
    #
    # print(product)
    # # 크기가 N인 0으로 채워진 빈 리스트를 만든다.
    # product_value = [0] * N
    #
    # # 10을 만들 수 있는 경우의 수?
    # # 19 28 73 46 55
    # # TC 1로 보자면
    # # box 4 5 6 9 10 이 채워져야함
    # for i in range(N):
    #     # product_value[product[i][0]] = product[i][1]
    #     product_value[i] = 0
    #     pass
    # print(product_value)
    N, M = map(int, input().split())
    product = [list(map(int, input().split())) for _ in range(M)]

    # dp[w]: 현재까지 고려한 상품들로 용량 w에서 얻을 수 있는 최대 가치
    dp = [0] * (N + 1)

    # 각 상품에 대해 역순으로 업데이트 (0/1 배낭 문제 표준 알고리즘)
    for size, value in product:
        for w in range(N, size - 1, -1):
            dp[w] = max(dp[w], dp[w - size] + value)

    print(f'#{tc} {dp[N]}')
