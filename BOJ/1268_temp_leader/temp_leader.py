import sys
sys.stdin = open("input1.txt")


N = int(input())

students= []

# counts = [[0]*5 for _ in range(N)]
counts =[0]*N

for _ in range(N):
    students.append(list(map(int,input().split())))

# print(students)
for i in range(N):
    visited = [True] * N
    for j in range(5):
        for k in range(N):
            if visited[k] and i!=k and students[i][j]==students[k][j]:
                counts[i]+=1
                visited[k] = False

print(counts.index(max(counts))+1)
