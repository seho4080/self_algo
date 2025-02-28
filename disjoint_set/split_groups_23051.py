import sys
sys.stdin = open('input.txt')

# N+1만큼 받고 
# [0]번째는 그냥 비워두기 
# 1~N+1까지 [0] 으로 채워두기 
# 숫자가 큰게 부모로 정의 
# set하나 만들어서 순회하면서 거기에 부모를 계속 추가 
# 
T = int(input())

# p = [0]*(N+1)

def make_set(x):
    p[x] = x
# [num for num in range]

def find_set(x):
    if x ==p[x]:
        return x
    return find_set(p[x])

# def find_set(x):
#     if x != p[x]:
#         p[x]=find_set(p[x])
#     return p[x]

def union(x, y):
    px = find_set(x)
    py = find_set(y)

    if px < py:
        p[py] = px
    else:
        p[px] = py

for tc in range(1, T+1):
    N,M = map(int,input().split())
    # 부모를 나타낼 리스트
    p = [0]*(N+1)
    for k in range(len(p)):
        make_set(k)
    
    # print(p)

    #팀원 만들 리스트
    temp_list = list(map(int, input().split())) 
    team_list =[]
    for i in range(0,len(temp_list),2):
        team_list.append(temp_list[i:i+2])
    # print(team_list[0])
    
    # 짝을 이루어가는 과정
    for team in team_list:
        union(team[0], team[1])
        
    # print(p)
    
    # 팀의 갯수를 나타낼 set
    team_set = set()
    for m in range(len(p)):
        team_set.add(find_set(m))
    
    # print(team_set)

    print(f'#{tc} {len(team_set)-1}')


