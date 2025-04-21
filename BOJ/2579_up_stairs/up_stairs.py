from collections import deque

# Q에 index랑 점수, stair_stack 넣어주면서 계속 진행하면 될 듯
def find_max(start):
    global values
    q =deque()
    q.append(start)

    while q:
        index, score, stack = q.popleft()
        # 스택이 0일 때는 한칸 더 가는 거 넣어보고 두칸 가는 거 넣어보고 
        if index == N:
            # print(score)
            # values.append(score)
            values = max(values, score)
            continue
        if stack <2:
            for i in range(1,3):
                if index+i<=N:
                    q.append((index+i, score+stairs[index+i], stack+1))
        # stack이 2일 때는 무조건 2칸 가야함
        else:
            if index+2<=N:

                q.append((index+2, score+stairs[index], 1))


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
