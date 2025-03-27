N = int(input())
coordinate=[]
for _ in range(N):
    coordinate.append(tuple(map(int,input().split())))

coordinate.sort()

# print(coordinate)

for i,j in coordinate:
    print(i, j)