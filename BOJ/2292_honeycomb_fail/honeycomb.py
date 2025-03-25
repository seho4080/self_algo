# 7-2+1 6
# 19-8+1 12
# 37-20+1 18
# 61-38+1 24

# 1,2,3,4,5,6,7,8,9,10 .....

# 나눈 값을
# 10억 나누기 6 -> 1.x억

# 333
# 333//6 == 55....3
# 55//2 = 27...1
# (1+X) *
# 1~N까지의 덧셈
# N(N-1)/2

X = int(input())
total_count = 0

if X % 6 != 0:
    total_count += 1
    X = X // 6
    N = 0
    while X != N*N-N:
        N += 1
    print(total_count+N)
else:
    X = X//6
    N = 0
    while X != N * N - N:
        N += 1
    print(total_count+N)
