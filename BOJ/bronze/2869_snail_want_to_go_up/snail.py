A, B, V = map(int, input().split())

start=0
count =0
while True:
    count+=1
    start+=A
    if start>=V:
        print(count)
        break
    start-=B
    