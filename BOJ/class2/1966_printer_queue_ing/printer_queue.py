from collections import deque

# 테케 갯수
T = int(input())
for _ in range(T):
    # 문서 갯수 N, 궁금한거 M
    N, M = map(int,input().split())



    importance_list =list(map(int,input().split()))
    # 최댓값
    start_max = max(importance_list)
    total_tuple = deque()

    for i in range(len(importance_list)):
        total_tuple.append((i,importance_list[i]))

    flag =True
    count=0
    while total_tuple:
        # 한 번 도는거
        if total_tuple[i][1]<start_max:
            temp =total_tuple.popleft()
            total_tuple.append(temp)
        else:
            print(i)
            temp1 =total_tuple.popleft()
            count+=1
            if temp1[0]==M:
                flag = False
                break
        start_max-=1

    print(count)