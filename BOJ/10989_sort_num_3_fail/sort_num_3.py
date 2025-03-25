N = int(input())

# num_list = []
# num_set = set()
# for _ in range(N):
#     temp_num = int(input())
#     num_list.append(temp_num)
#     num_set.add(temp_num)
#
# num_set = sorted(num_set)
# sorted_list =[]
# # 그냥 sorted 하고 reversed = True 하면 될 거 같은데
#
# while num_list:
#     for i in num_set:
#         for j in num_list:
#             if i==j:
#                 sorted_list.append(j)
#                 num_list.pop(j)
#
# print(sorted_list)


num_list = []
for _ in range(N):
    temp_num = int(input())
    num_list.append(temp_num)

num_list = sorted(num_list)
for i in num_list:
    print(i)