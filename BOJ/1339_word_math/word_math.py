import sys
sys.stdin = open("sample1.txt")

T = 4

for tc in range(1,T+1):
    N = int(input())
    # word_list = [list(map(str,input().split())) for _ in range(N)]
    # num = [0,1,2,3,4,5,6,7,8,9]
    # num =str(num)
    num = [0,1,2,3,4,5,6,7,8,9]
    str_num = list(map(str, num))

    word_list = [list(input().strip()) for _ in range(N)]
    print(max(len(row) for row in word_list))
    for i, j in enumerate(word_list):
        print(i,j)
    
    a = 'a'
    b = 'c'
    print(a+b)
    test= ['1','2','3','5']
    test = [test[0]+test[1]+test[2]+test[3]]
    test = list(map(int,test))
    print(test)

    while word_list:
        pass
    