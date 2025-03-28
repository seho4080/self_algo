N = int(input())

str_N = str(N)
start_search = N-(len(str_N)*9)
flag = True

if start_search<0:
    start_search=0

for i in range(start_search,N):
    order = len(str_N)
    temp = i
    while order>=1:
        j= i%(10**order)
        order-=1
        temp+=j//(10**order)
        # print(j, i)
        # print(temp)
    if temp==N:
        print(i)
        flag = False
        break

if flag:
    print(0)

# 씁.....