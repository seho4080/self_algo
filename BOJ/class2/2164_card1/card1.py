N = int(input())

#짝수 case
start =N
if N%2 == 0:
    while N !=1:
        if N%2==0:
            N=N/2
            print(N)
        else:
            N = (N-1)/2
            start-=2
            print(N)
else:
    N-=1 
    start-=1
    while N!=1:
        if N%2==0:
            N=N/2
            print(N)
        else:
            N = (N-1)/2
            start-=2
            print(N)
print(start)
