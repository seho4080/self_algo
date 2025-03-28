import sys
sys.stdin = open('sample2.txt')


T = 4

for tc in range(1,T+1):
    chess_list = [list(map(str, input())) for _ in range(8)]
    count =0
    # print(len(chess_list[0]))
    # print(chess_list[0])
    for i in range(len(chess_list)):
        for j in range(len(chess_list[0])):
            if (i==0 or i%2==0) and (j==0 or j%2==0) and chess_list[i][j]=='F':
                count+=1
            if (i%2==1) and (j%2==1) and chess_list[i][j]=='F':
                count+=1

    print(count)