K , N = map(int, input().split())

lenght_list =[int(input()) for _ in range(K)]

A = sum(lenght_list)
# print(A)

start = A//N
# print(start)

flag = True

while flag:
    temp = 0
    for i in range(K):
        # print(lenght_list[i]//start)
        temp += lenght_list[i]//start
    
    if temp==N:
        flag = False
    else:
        start-=1

print(start)