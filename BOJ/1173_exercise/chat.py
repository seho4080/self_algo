N, m, M, T, R = map(int, input().split())

time = 0
X = m

if m + T > M:
    print(-1)
else:
    while N > 0:
        if X + T <= M:
            X += T
            N -= 1
        else:
            X = max(m, X - R)
        time += 1
    print(time)


N, m, M, T, R = map(int, input().split())

# 운동 불가 조건
if m + T > M:
    print(-1)
else:
    time = 0
    X = m
    while N > 0:
        if X + T <= M:
            X += T
            N -= 1
            time += 1
        else:
            # 몇 번 쉬어야 운동 가능한지 계산
            recover_time = (X + T - M + R - 1) // R
            # 회복 후 맥박 계산
            X = max(m, X - R * recover_time)
            time += recover_time
    print(time)
