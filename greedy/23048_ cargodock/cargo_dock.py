import sys
sys.stdin = open("input.txt")

T = int(input())


for tc in range(1,T+1):
    use_count = 1
    application_count = int(input())
    Usage_history = []
    for _ in range (application_count):
        Usage_history.append(list(map(int,input().split())))
    # 정렬
    # Usage_history.sort() 뒤에 거 기준으로 정렬
    Usage_history = sorted(Usage_history, key=lambda x: x[1])
    # print(Usage_history)
    start_end = Usage_history[0][1]
    for i in range(1, len(Usage_history)):
        if Usage_history[i][0] < start_end:
            # print("?",start_end)
            continue

        else:
            use_count += 1
            # print(start_end)
            start_end = Usage_history[i][1]




    print(f'#{tc} {use_count}')