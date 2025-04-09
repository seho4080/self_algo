from collections import deque

N,K = map(int,input().split())

josep = deque(i+1 for i in range(N))
final_list = []
# print(josep[0])
while josep:
    for _ in range(K-1):
        a = josep.popleft()
        josep.append(a)

    final_list.append(josep.popleft())
# print("<" ,"".join(map(str, final_list)), ">")
print("<" + ", ".join(map(str, final_list)) + ">")