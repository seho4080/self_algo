# TC = 10
# row = 100
# max - min 값이 가장 작아지게 해야 한다.
# 가장 높은 것이 가장 낮은 것에 추가될 수 있게 하면 될 것 같다.
import sys
sys.stdin = open("input.txt")

T = 10

for tc in range (1, T+1):
    # block_list =[]
    left_move_count =int(input())
    block_list = list(map(int,input().split()))
    print(block_list)