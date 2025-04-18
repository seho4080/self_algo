# 0~N개까지 베는 경우를 다 찾아 볼 수 있지 않나요?
# 조합으로 찾아서 베고 visited로 확인하면서 최단거리를 정하는거지 필드크기는 최대 10*10 에 K는 최대 5까지니까
# min 정해 놓고 넘으면 out하는 backtracking도 넣으면 완 ㅋ 벽
# (최단 거리가 아닌, 최소 리모컨 조작 횟수임에 유의하라.) 아 최소 리모컨이네
# 'G' : RC카가 이동 가능한 땅
# 'T' : RC카가 이동이 불가능한 나무
# 'X' : 현재 RC카의 위치
# 'Y' : RC카를 이동 시키고자 하는 위치
# 최소회전 + 최단거리
# 값을 확인하면서 갈까?
# start, end 값은 정해져 있으니까
import sys
sys.stdin = open("sample_input.txt")

T = int(input())

for tc in range(1, T+1):
    N, K = map(int, input().split())
    start_map = [list(map(int, input().split())) for _ in range(N)]
    start, end = 0, 0
