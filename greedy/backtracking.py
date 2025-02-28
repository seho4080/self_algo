import copy
def search(coins, amount):
    
    coins.sort(reverse = True)
    result = [{}]
    min_coins = [float("inf")]
    def backtrack(remaining, index, current_comb, current_count):
        # nonlocal min_coins

        # 기저조건: 남은 금액이 0이 되면 
        if remaining==0:
            # if current_count < min_coins:
                # min_coins = current_count
            if current_count <min_coins[0]:
                min_coins[0]= current_count
                result[0] = current_comb.copy()
            return result[0]
        # 가지치기 : 현재 사용한 동전 수가, min_coins보다 커지면 조사할 의미가 없음
        if current_count<= min_coins[0]:
            return
        for i in range(index,len(coins)):
            coin = coins[i]
            if coin <= remaining:
                # 현재 동전을 최대한 사용 
                max_count = remaining//coin
                for count in range(max_count, 0, -1):
                    current_comb[coin] = count 
                    backtrack(remaining-coin *count,i+1,current_comb, current_count+ count)
                    del current_comb[coin]   
    
    return result[0]

coins = [1,5,10,50,100,500]

amount = 482

result = search(coins, amount)

for coin,count in result[0].items():
    print(f'{coin}원: {count}개')