import sys

sys.stdin = open("input.txt")

T = int(input())

for tc in range(1,T+1):
    # 노드 갯수 : V
    # 간선 갯수 : E 
    V, E = map(int,input().split())
    
    # 간선 정보
    # E_list[0]=  n1,  n2,  w
    #            노드 노드 가중치
    E_list = []
    for _ in range(E):
        E_list.append(list(map(int,input().split())))

    # 가중치의 합 
    total_w = 0

    # 사이클 확인용 set
    check_set = set()

    # 가중치가 낮은 순서대로 정렬 
    E_list.sort(key = lambda x: x[2])
    # print(E_list)
    for i in range(len(E_list)):
        # 조건 통과하면 간선 정보를 set에 넣는다. 
        # set에 들어간 것들은 간선으로 이어졌다는 의미
        # total_w에 가중치를 더해줌
        # 조건 : set안에 노드1, 노드2 정보 중 둘 다 있을 때만 안됨
        if E_list[i][0] in check_set and E_list[i][1] in check_set:
            continue
        else:
            check_set.add(E_list[i][0])
            check_set.add(E_list[i][1])
            total_w+=E_list[i][2]

    # print(len(check_set))

    print(f'#{tc} {total_w}')