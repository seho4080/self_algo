import sys
sys.stdin = open("sin.txt")

T = int(input())


for tc in range(1, T+1):
    # 주머니 갯수, 나눠줄 주머니 갯수
    pocket, distrubute_pocket = map(int, input().split())
    # 주머니에 들어있는 구슬 갯수들
    bead_list = list(map(int,input().split()))
    bead_list.sort()
    # print(bead_list)
    # print(pocket-distrubute_pocket)
    # 최소값을 담을 리스트
    min_result_list=[]
    for i in range(pocket-distrubute_pocket+1):
        temp = bead_list[i:i+distrubute_pocket]
        min_result_list.append(max(temp)-min(temp))
        # min_result_list.append(bead_list[i:distrubute_pocket-1])
    bead_list.sort(reverse=True)
    for i in range(pocket-distrubute_pocket+1):
        temp = bead_list[i:i+distrubute_pocket]
        min_result_list.append(max(temp)-min(temp))

    print(f'#{tc} {min(min_result_list)}')