import sys
from collections import deque
sys.stdin =open("input.txt")

N = int(input())

class_time = deque()

for _ in range(N):
    class_time.append(list(map(int, input().split())))

# 강의실을 이어서 하면 숫자가 추가가 안됨 ?
# ex) 1~3, 3~5하면 강의실 1개
# 2~4 강의실 1개
# 그냥 안 겹치면 무조건 다른 강의실을 써야 하나?
# 최대한 많이 쓰면서 없애 나가야함
# 시작시간을 기준으로 하면, 안되나?
# 끝 시간을 기준으로 해야하나?

# 최소 필요 강의장 수 
min_classroom = 0

class_time.sort(reverse=True, key=lambda x : x[1])

# print(class_time)

temp_class = class_time[:]

for k in range(len(class_time)):
    if class_time[k] in temp_class:
        min_classroom += 1
        time_set = temp_class.popleft()
        i = -1
        for temp in temp_class:
            i += 1
            if time_set[0] >= temp[1]:
                time_set = temp
                temp_class.pop(i)


print(min_classroom)
                
            