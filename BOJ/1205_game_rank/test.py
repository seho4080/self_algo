import sys

sys.stdin = open("input1.txt")

T = int(input())

for tc in range(1, T + 1):
    N, my_score, P = map(int, input().split())

    if N > 0:
        score_list = list(map(int, input().split()))
    else:
        # 리스트가 비어있으면 무조건 1등
        print(1)
        continue

    # 내 점수를 리스트에 추가하고 내림차순 정렬
    score_list.append(my_score)
    score_list.sort(reverse=True)

    # 내 점수의 순위 계산 (1부터 시작하도록 +1)
    rank = score_list.index(my_score) + 1

    # 리스트가 P개를 초과하고, 내 점수가 P위 안에 들어가지 못하면 -1
    if len(score_list) > P and score_list[P - 1] >= my_score:
        print(-1)
        print(rank)
    else:
        print(rank)
