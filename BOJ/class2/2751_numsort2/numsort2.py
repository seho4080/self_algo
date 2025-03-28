N = int(input())
num_list =[int(input()) for _ in range(N)]

num_list.sort(reverse=False)

for num in num_list:
    print(num)

