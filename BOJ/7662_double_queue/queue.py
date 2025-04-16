from collections import deque

T = int(input())

for _ in range(1,T+1):
    K = int(input())
    q = deque()
    excute_list = [list(map(str, input().split())) for _ in range(K)]
    # for _ in range(K):
        # excute_list.append(tuple(map(str, input().split())))
    
    for excute in excute_list:
        excute[1]=int(excute[1])
    
    for excute in excute_list:
        if excute[0]=='I':
            q.append(excute[1])
            # list로 바꿔서 정렬
            sorted_list = sorted(q)
            # 다시 deque로 변환
            q = deque(sorted_list)
            # print(q)
        if excute[0]=='D':
            try:
                if excute[1]==-1:
                    q.popleft()
                if excute[1]==1:
                    q.pop()
            except:
                continue
    if not q:
        print("EMPTY")
    else:
        # print(q)
        sorted_list = sorted(q)
        print(max(sorted_list), min(sorted_list))