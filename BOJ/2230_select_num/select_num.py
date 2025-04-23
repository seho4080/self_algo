N, M = map(int, input().split())
num_list =[]
# num_list =set()


for _ in range(N):
    num_list.append(int(input()))
    # num_list.add(int(input()))

num_list = sorted(num_list)

min_diff = 999999999
for i in range(len(num_list)):
    for j in range(i+1, len(num_list)):
        if abs(num_list[i]-num_list[j])>=M:
            min_diff = min(min_diff, abs(num_list[i]-num_list[j]))
            break
    if min_diff ==M:
        break

print(min_diff)