N = int(input())
num_list = list(map(int, input().split()))
X = int(input())

num_list.sort()

count = 0
for i in range(N):
    if num_list[i]>=X:
        break
    for j in range(i+1, N):
        if num_list[i]+num_list[j]>X:
            break
        if num_list[i] + num_list[j]== X:
            count+=1
    
print(count)