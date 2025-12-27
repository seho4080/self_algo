# 등자수열을 이룬다미
# 숫자 N이 주어짐 

N = int(input())

# ex) N = 210 Answer = 105
# 99 + 6 = 105
# 123
# 135
# 147
# 159

# 210
# 234
# 246
# 258

# 840


# 앞뒤로 둘다 등차를 만들어야함 
# 
start =99
if N < 100:
    print(N)
elif N <= 1000:
    for i in range(100,N+1):
        a = i//100
        b = i//10%10
        c = i%10
        if (a-b) == (b-c):
            start+=1
    print(start)