import sys

sys.stdin = open("input.txt")

"""
나무 N개
홀수 날 물주면 +1
짝수 날 물주면 +2

Priority Rule.
1. 홀수날짜
    1-1. 홀수에 물주기
    1-2. 짝수에 물주기
2. 짝수날짜
    1-1. 짝수에 물주기
    1-2. 홀수에 물주기
+) 최소 값에 물을 줘야 함

모든 나무의 키가 첫날 max와 같아지는 최소날짜 수
"""

T = int(input())
for tc in range(1, T + 1):
    N = int(input())
    trees = list(map(int, input().split()))
    max_height = max(trees)
    left_height = []
    for tree in trees:
        if max_height - tree > 0:
            left_height.append(max_height - tree)

    day = 0
    while left_height:
        day += 1
        if left_height == [2] and day % 2 == 1:
            continue
        water = False
        n = len(left_height)
        left_height.sort()
        # 홀수 날
        if day % 2 == 1:
            for i in range(n):
                # 남은 홀수에 물을 준다
                if left_height[i] % 2 == 1:
                    left_height[i] -= 1
                    if left_height[i] == 0:
                        left_height.pop(i)
                    water = True
                    break
            # 남은 홀수가 없다
            if not water:
                left_height[0] -= 1
        # 짝수 날
        else:
            for i in range(n):
                # 남은 짝수에 물을 준다
                if left_height[i] % 2 == 0:
                    left_height[i] -= 2
                    if left_height[i] == 0:
                        left_height.pop(i)
                    water = True
                    break
            # 남은 짝수가 없다
            if not water:
                for i in range(n):
                    if left_height[i] > 2:
                        left_height[i] -= 2
                        break

    print(f"#{tc} {day}")
