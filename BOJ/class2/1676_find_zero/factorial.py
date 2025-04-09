N = int(input())

start = 1

for i in range(1,N+1):
    start *=i

divide=1
zero_num =0
for i in range(1,len(str(start))):
    divide*=10
    # print(divide)
    if start%divide == 0:
        zero_num+=1

# print(len(str(start)))
print(zero_num)