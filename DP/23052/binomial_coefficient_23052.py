import sys
sys.stdin = open("input.txt")
#
# def binomial_cofficient(n,k):
#     if k == 0 or k == n:
#         return 1
#     return binomial_cofficient(n-1, k-1)+binomial_cofficient(n-1, k)
#
# T = int(input())
#
#
# for tc in range(1,T+1):
#     n, a, b = map(int,input().split())
#     print(f'#{tc} {binomial_cofficient(n, n-a)}')





def bino(n, k):
    B = [[0 for _ in range(k+1)] for _ in range(n+1)]

    for i in range(n+1):
        for j in range(min(i, k) + 1):
            if j == 0 or j == i:
                B[i][j] = 1
            else:
                B[i][j] = B[i-1][j-1] + B[i-1][j]

    return B[n][k]


T = int(input())


for tc in range(1,T+1):
    n, a, b = map(int,input().split())
    print(f'#{tc} {bino(n, n-a)}')