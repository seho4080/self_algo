N, M = map(int, input().split())

set_prices = []
individual_prices = []

for _ in range(M):
    set_price, individual_price = map(int, input().split())
    set_prices.append(set_price)
    individual_prices.append(individual_price)

if N%6!=0:
    need_set = (N//6)+1
    need_set1= (N//6)
    need_indi = N%6
    temp1 = need_set1 * min(set_prices) + need_indi*min(individual_prices)
    temp2 = N*min(individual_prices)
else:
    need_set = (N//6)
    temp1= 999999999
    temp2 = N*min(individual_prices)
mincost = min ( temp2,temp1 , need_set * min(set_prices))

print(mincost)