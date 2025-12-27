# 가장 큰 정사각형을 찾아야함 
# i, j로 순차 탐색을 할 거임 
# 먼저 대각선에 있는것 부터 찾는게 낫지 않나?
# 위아래에 다 찾고 대각선이 안맞는거 보다, 대각선 찾고 i, j 에 대각선 만큼 크기를 더한 값을 두 번 다시 찾느거지 
# 이건 0이랑 i, j 리스트에 담긴 값을 찾을 때 헷갈리는 것만 조심하면 금방 풀 수 있을 듯한 문제같음 

N, M = map(int, input().split())

nums = []

for i in range(N):
    nums.append(list(input().strip()))

# 나올 수 있는 최대 정사각형 크기
# 근데 대각선으로 찾으면 상관없는거 아닌가?
max_num = N if N <= M else M

# 브루탈 포스로 하는거겠지?

# 제일 작은 정사각형
min_num = 1 

# 기본 정사각형 크기 
base_num =0


# 탐색 시작 
# print(nums)
# print(max_num)
for i in range(N):
    for j in range(M):
        # 0, 1 부터 봐야지
        for k in range(1, max_num):
            # print(i, j, k)
                
            # 대각선이 배열 범위 안에 있는지 확인
            if i + k < N and j + k < M:
                # 대각선이 맞나 확인
                if nums[i][j] == nums[i+k][j+k]:
                    # 대각선이 맞으면 양옆의 숫자확인
                    # 숫자 확인하고 정사각형 크기 늘리기 ok 
                    if nums[i][j] == nums[i+k][j] and nums[i][j] == nums[i][j+k]:
                        base_num = k + 1 if base_num < k + 1 else base_num
                        # 이러면 안되고 늘리는 숫자를 따로 만들었다 
                        # 그리고 예외처리도 해놓고 이걸 어케하지
            else:
                continue


if base_num<=min_num :
    print(1)

else :
    print(base_num*base_num)
