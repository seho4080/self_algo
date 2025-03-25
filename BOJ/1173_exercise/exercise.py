N, m, M, T, R = map(int, input().split())

time = 0
X = m

if m+T > M:

    print(-1)

else:
    while N > 0:
        if X+T <= M:
            X = X+T
            N -= 1
            time += 1
        elif X+T > M:
            
            if X-R <= m:
                X = m
            else:
                X = X-R
            time += 1

    print(time)