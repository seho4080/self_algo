import sys
sys.stdin = open('sample_in.txt')
input = sys.stdin.readline

def can_finish(start, jewel_positions):
    # """
    # 현재 시작 위치 'start'에서 보석들을 순서대로 제거할 수 있으면 True, 
    # 가장 가까운 보석이 2개 이상이면 실패로 False 반환.
    # """
    used = set()
    current_pos = start

    # 모든 보석을 제거할 때까지 반복
    while len(used) < len(jewel_positions):
        min_dist = float('inf')
        min_candidates = []
        for i, jp in enumerate(jewel_positions):
            if i in used:
                continue
            d = abs(current_pos - jp)
            # 최소 거리 갱신
            if d < min_dist:
                min_dist = d
                min_candidates = [(d, jp, i)]
            elif d == min_dist:
                min_candidates.append((d, jp, i))
        
        # 최소 거리 보석이 2개 이상이면 실패 조건
        if len(min_candidates) > 1:
            return False
        
        # 가장 가까운 보석을 제거하고, 그 위치로 이동
        _, next_pos, idx = min_candidates[0]
        current_pos = next_pos
        used.add(idx)
    
    # 모든 보석 제거 가능하면 성공
    return True

def find_min_start_movement(N, M, jewel_positions):
    # """
    # 시작점은 원래 M-1 (인덱스 기준)이며, 
    # 좌우로 이동하면서 게임 완료(보석 제거) 가능한 최소 이동 거리(칸 수)를 리턴.
    # """
    origin = M - 1

    # move: 시작점 이동 칸 수
    for move in range(N):
        # 왼쪽 이동
        left_pos = origin - move
        if 0 <= left_pos < N and can_finish(left_pos, jewel_positions):
            return move
        # 오른쪽 이동
        right_pos = origin + move
        if 0 <= right_pos < N and can_finish(right_pos, jewel_positions):
            return move

    return -1  # 문제 조건상 여기까지 도달하는 경우는 없다고 가정

# 메인 실행부
T = int(input())
for tc in range(1, T+1):
    N, M = map(int, input().split())
    arr = list(map(int, input().split()))
    
    # 보석 위치: 배열에서 값이 1인 인덱스를 모음
    jewel_positions = [i for i, v in enumerate(arr) if v == 1]
    
    answer = find_min_start_movement(N, M, jewel_positions)
    print(f"#{tc} {answer}")
