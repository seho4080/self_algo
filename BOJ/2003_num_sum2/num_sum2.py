N, M = map(int, input().split())

num_list = list(map(int, input().split()))
# print(num_list)
count = 0
for i in range(N):
    temp_sum =num_list[i]
    if temp_sum ==M:
        count+=1
    for j in range(i+1,N):
        temp_sum += num_list[j]
        if temp_sum>M:
            break
        elif temp_sum ==M:
            # print(i,j)
            count+=1
            break

print(count)