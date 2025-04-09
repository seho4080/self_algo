N, K = map(int, input().split())

a = N

num_list= [i for i in range(1,N+1)]
josep =[]
print(num_list)

#
out_index = K-1

while num_list:
    if out_index > a:
        out_index-=a
        a = len(num_list)
        continue
    temp = num_list[out_index%a]
    josep.append(temp)
    out_index+=K

print(josep)