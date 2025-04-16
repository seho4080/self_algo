from collections import deque
from sys import stdin


T = int(stdin.readline())

for _ in range(1,T+1):
    K = int(stdin.readline())
    q = deque()
    input = stdin.readline
    excute_list = [input().split() for _ in range(K)]
    # excute_list = [list(map(str, input().split())) for _ in range(K)]
    # for _ in range(K):
        # excute_list.append(tuple(map(str, input().split())))
    start = 0
    end = K

    for excute in excute_list:
        excute[1]=int(excute[1])
    
    for excute in excute_list:
        if excute[0]=='I':
            q.append(excute[1])
    start = 0
    end = len(q)-1

    for excute in excute_list:

        if excute[0]=='D':
            if start > end:
                continue 
            if excute[1] == -1:
                end -= 1
            elif excute[1] == 1:
                start += 1     

    

    
    if start >end :
        print("EMPTY")
    else:
        # print(q)
        sorted_list = sorted(q)
        print( sorted_list[end], sorted_list[start])