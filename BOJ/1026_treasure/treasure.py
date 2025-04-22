from itertools import permutations
N = int(input())

A = list(map(int,input().split()))
B = list(map(int, input().split()))

A_lists = permutations(A)
min_cost = 999999
for A_list in A_lists:
    temp = 0
    for i in range(len(A_list)):
        temp += A_list[i]*B[i]
        if temp>min_cost:
            break
    min_cost = min(min_cost,temp)
print(min_cost)