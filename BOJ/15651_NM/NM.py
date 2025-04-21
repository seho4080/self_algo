M, N = map(int, input().split())

def dfs(N, num_list,a):
    temp = a
    if len(temp)==N:
        print(" ".join(map(str, temp)))
        return
    for i in range(len(num_list)):
        temp.append(num_list[i])
        dfs(N, num_list,temp)
        temp.pop()

num_list = [i for i in range(1,M+1)]
dfs(N,num_list,a=[])