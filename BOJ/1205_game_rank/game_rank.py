import sys 
sys.stdin = open("input1.txt")

T = int(input())

for tc in range(1,T+1):
    N, my_score, P = map(int, input().split())

    score_list = []
    index = 1
    if N>0:
        score_list= list(map(int, input().split()))
    else:
        print(1)
        continue
    print(score_list)
    # 숫자가 포함되어 있을경우
    if my_score in score_list:
        # 인덱스가 겹칠때 마지막 인덱스를 찾아야하는데...
        index = score_list.index(my_score)
        if index+1 >= P:
            print(-1)
        else:
            print(score_list.index(my_score)+1)
    else:
        for i in range(P):
            if my_score<=score_list[i]:
                index=i+1
        if i<=P:
            print(index+1)
        else:
            print(-1)