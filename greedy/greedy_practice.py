def search(coins, amount):
    
    coins.sort(reverse = True)
    result = {}
    for coin in coins :
        if amount>=coin:
            count =amount//coin
            amount = amount % coin
            result[coin] = count

    return result

coins = [1,5,10,50,100,500]

amount = 482

result  = search(coins, amount)

for coin,count in result.items():
    print(f'{coin}원: {count}개')