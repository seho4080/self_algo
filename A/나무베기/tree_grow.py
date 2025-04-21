import sys
sys.stdin = open("Sample_input")

T = int(input())

for tc in range(1, T+1):
    # 나무 갯수
    N = int(input())
    # 나무 높이 들어있는 리스트
    tree_list = []
    
    for _ in range(N):
        tree_list.append(list(map(int, input().split())))
        
    # 홀 짝 갯수
    odd, even = 0, 0
    # 나무중에 제일 큰 수
    max_tree = max(tree_list)
    
    # 어제 생각한 방법 
    # 줄줄이 나열 
    # 차례대로 2, 1이 남을 때 까지 계속 숫자 빼기 진행
    # temp_list 만들고 2,1 남은거 넣어 놓고 tree_flag에 따라서 하나씩 제거하면서 진행?
    for i in range(len(tree_list)):
        tree_list[i] = max_tree-tree_list[i]
        
    # MAX-i 값이 들어있는 리스트 
    print(tree_list)
    

    
    
    
    
    # 지현이 방법
    # 처음부터 짝수 갯수 홀수 갯수를 만듬
    # 그 홀짝 최대한 맞춰줌 
    # 짝-> 홀 가능, 홀-> 짝 불가능 
    # 홀==짝 , 홀>짝, 짝>홀, 짝+1 == 홀 case 나눔 
    # 몫이랑 나머지로 구하면 짝, 홀 갯수를 쉽게 구할 수 있음. 
    # 필요한 숫자 갯수를 먼저구하고 실제로 그 다음에 처리를 시작, 
    # 1부터 시작하니까 제거 시작
    # 홀수만 4개 나온다? 그럼 홀수만 구해야함 