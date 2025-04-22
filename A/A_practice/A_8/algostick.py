# [제약조건]
# 1. 초기 예치금 (Ms) 은 300 이상 1,000 이하의 정수이다. (300 ≤ Ms ≤ 1,000)
# 2. 월별 불입금액 (Ma) 은 0 이상 100 이하의 정수이다. (0 ≤ Ma ≤ 100)
# 3. 주어지는 과거 데이터 기간 (L) 은 8 이상 15 이하로 주어지며, 월 단위이다. (8 ≤ L ≤ 15)
# 4. 주어지는 과거 데이터 종목 수 (N) 는 3 이상 15 이하이다. (3 ≤ N ≤ 15)
# 5. 주식의 가격은 100이상 2,000 이하의 정수이다.
# 6. 매월 주가 등락폭의 최대 범위는 ±30% 까지이다.
# 7. 주식은 보유한 현금 한도 내에서만 매수가 가능하며, 정수 개의 단위로만 거래 할 수 있다.
# 8. 주식 매매 시 발생하는 수수료는 없다.
# 9. 매월 보유한 주식은 항상 그 다음 달에 모두 팔아야 한다.
# 10. 매달 주식 매매를 반드시 해야 하는 것은 아니다.
# (투자할 종목이 없다면 저축하여 현금으로 보유 가능하다.)
# 11. 각각의 주식 시세는 0 개월 차 시세도 주어진다.
# (따라서 과거 데이터 기간이 L 로 주어졌을 때, 각 종목당 시세는 L+1 개씩 주어진다.)
# 12. 주식 거래 과정에서 원금과 수익의 합계가 100,000 이상 올라가는 경우는 입력으로 주어지지 않는다.

# 초기 금액 Ms
# 매달 들어오는 돈 Ma
# 투자를 할 수도 있고 아닐 수도 있고 
# 다음달에는 무조건 팔아야 하고 판 즉시 살 수 있고 
# 사는 경우의 수를 파악 해야함 이득이 최대가 되는 조합을 찾아야함
# 매달의 최적의 조합을 찾는거임 
# 일단 다음 달 수익이 이번달 수익보다 낮으면 안삼 == 수익률이 떨어진다면
# 전부 수익이 떨어진다면 그냥 잔고를 가지고 있음 
# 다음 달에 반드시 팔아야 하기 때문에
# greedy하게 조합을 써야 하는 문제 같음 
# 매번 최선의 결과를 얻어내고 그것 얻어 낼 때 조합을 써야하기 때문이다. 

import sys
sys.stdin = open("알고스탁_sample.txt")

# 최적의 조합을 찾게 되는 함수 
def find_max_profit():
    global max_profit 
# 투자하고 남은 돈이랑 투자로 회수하는 돈 다 더해서 반환
# 전달 주식 금액이 이번달 금액보다 큼
# for i in range():


    return max_profit
input = sys.stdin.readline

T = int(input())

for tc in range(1,T+1):
    Ms, Ma = map(int, input().split())
    N, L = map(int, input().split())
    # 0~L-1까지 있음 
    # 마지막에 L-1의 값의 주식들이 매도됨
    stock_history =[]
    for _ in range(N):
        stock_history.append(list(map(int, input().split())))
    # 몇 개월 후 끝나냐
    start_money = Ms
    month = 1
    while month <= L :
        max_profit = 0
        # 다음달이 이번달 보다 주식가격이 높은 것만 골라 
        # 전달 주식 금액이 이번달 금액보다 큼
        temp = []
        for i in range(len(stock_history)-1):
            if stock_history[i][month] <= stock_history[i][month-1]:
                pass 
            else: 
                temp.append(stock_history[i])


        # 매달 최적의 투자를 한다. 투자금 바로 그냥 받아버려
        start_money = find_max_profit(start_money, temp)
        start_money += Ma
        month += 1