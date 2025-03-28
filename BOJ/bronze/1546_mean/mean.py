N = int(input())

num_list = list(map(int, input().split()))


max_num = max(num_list)
len_num = len(num_list)
sum_num = sum(num_list)

print(sum_num/(max_num*len_num)*100)