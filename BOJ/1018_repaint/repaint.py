N, M = map(int, (input().split()))

def min_repaint(chess):
    white_start = 0
    black_start = 0
    flag = True
    flag1 = True
    for i in range(8):
        # 짝수 일때 W를 먼저 함
        if (i+1)%2==1:
            flag = True
        else:
            flag = False
        for j in range(8):
            # j가 짝수일 때 
            if (j+1)%2==1:
                flag1 =True
            # j가 홀수일 때
            else: flag1 = False
            # print(i,j)
            # print(chess[i][j])
            # 짝짝 일 때 
            if flag and flag1:
                if chess[i][j]=="W":
                    black_start+=1
                else: 
                    white_start+=1
            # 짝홀 일때
            elif flag and not flag1:
                if chess[i][j]=='B':
                    black_start+=1
                else:
                    white_start+=1
            # 홀짝 일때
            elif not flag and flag1:
                if chess[i][j]=='B':
                    black_start+=1
                else:
                    white_start+=1
            # 홀홀 일때
            elif not flag and not flag1:
                if chess[i][j]=="W":
                    black_start+=1
                else: 
                    white_start+=1

        # print(black_start,white_start)
    return min(black_start,white_start)


chess =[]
for _ in range(N):
    chess.append(list(map(str,input().strip())))

min_cost = 999999

for i in range(M-7):
    for j in range(N-7):
        chess1=[]
        for k in range(8):
            chess1.append(chess[k+j][i:i+8])
        # print(chess1)
        temp = min_repaint(chess1)
        min_cost = min(min_cost, temp)
        # print(min_cost)

print(min_cost)