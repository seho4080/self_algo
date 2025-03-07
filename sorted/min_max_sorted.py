import sys
from collections import deque
sys.stdin = open("input.txt")

T = int(input())

for tc in range(1,T+1):
    # 들어오는 숫자 갯수
    N = int(input())
    temp_list = sorted(list(map(int,input().split())))
    num_list = deque(temp_list)

    # print(num_list)
    result =[]
    for i in range(len(num_list)):
        if i%2==0:
            result.append(num_list.pop())
        else:
            result.append(num_list.popleft())

    last_result = []
    for i in range(10):
        last_result.append(result[i])

    # unpack
    print(f'#{tc} {" ".join(map(str, last_result))}')
