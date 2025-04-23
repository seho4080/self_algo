# 반례 없었으면 못풀었음 ;;

N = int(input())
num_list = list(map(int, input().split()))

num_list.sort()

count = 0

# print(num_list)
for i in range(N):
    target = num_list[i]
    left = 0
    right = N-1
    while left<right:
        if num_list[left]==target and left==i:
            left+=1
            continue            
        if num_list[right]==target and right ==i:
            right-=1

            continue
        if num_list[left]+num_list[right]==target:
            count +=1
            break
        elif num_list[left]+num_list[right]<target:
            left+=1
        else:
            right-=1

print(count)