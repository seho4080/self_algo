N, S = map(int, input().split())

# 정렬
num_list = list(map(int,input().split()))

# 깊이가 1000이상이 된다 싶으면 바로 DFS는 포기 해야 합니다. 
# sum >= S sum이 더해진 숫자중에 가장 짧은 경우 몇 번 더해졌는가

# 최소 횟수
shortest = 999999999
left = 0
right =0
temp_sum = num_list[0]
# 최단길이가 1인 예외케이스
if max(num_list)>=S:
    print(1)
else:
    temp_shortest=1
    # while조건에서 문제 생김
    # 여기서 끝낼거 아니면 while내부에서 끝내야 함
    while left<N-1 and right<=N:
        # print(shortest)

        # 총합이 더 크면 왼쪽 하나 줄여봄
        if temp_sum >= S:
            temp_sum-=num_list[left]
            left+=1
            temp_shortest-=1
        # 총합이 낮으면, 오른쪽 하나 더 더해봄
        else:
            right+=1
            temp_shortest+=1
            temp_sum+=num_list[right]
        # 계산을 다해보고 최소값을 찾음
        if temp_sum>= S:
            shortest = min (temp_shortest, shortest)
            print(temp_sum, temp_shortest)    
    print(shortest)