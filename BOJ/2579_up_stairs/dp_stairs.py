from collections import deque



N = int(input())

stairs =[0]

for _ in range(N):
    stairs.append(int(input()))

# 2가 되면 다음 것 못 밟고 무조건 다다음거 밟고 초기화
stair_stack = 0

score = 0

#점수 담을 리스트 
values=0
# print(stairs)
find_max( (0,0,0) )
print(values)
