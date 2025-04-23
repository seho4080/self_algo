N, S = map(int, input().split())

# 정렬
num_list = list(map(int,input().split()))
num_list.sort(reverse = True)

# 깊이가 1000이상이 된다 싶으면 바로 DFS는 포기 해야 합니다. 
# sum >= S sum이 더해진 숫자중에 가장 짧은 경우 몇 번 더해졌는가

# 최소 횟수
min_times = 0

right =0
temp_sum = 0
flag = False
for j in range(len(num_list)):
    temp_sum+=num_list[j]
    min_times+=1
    if temp_sum >=S:
        flag = True
        break

if flag:
    print(min_times)
else:
    print(0)