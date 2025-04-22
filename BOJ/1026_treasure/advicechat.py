N = int(input())

A = list(map(int,input().split()))
B = list(map(int, input().split()))

temp_B=[]
for i in range(len(B)):
    temp_B.append((B[i],i))
# 작은 순서대로 정렬
temp_B.sort()
# print(temp_B)

B_index=[]
for i in range(len(B)):
    value, index=temp_B[i]
    B_index.append(index)

temp_A = [0]*len(A)

for i in range(len(B_index)):
    temp_A[B_index[i]]= max(A)
    temp= A.index(max(A))
    A.pop(temp)

min_cost =0
# print(temp_A)
# print(B)
for j in range(len(temp_A)):
    min_cost +=temp_A[j]*B[j]
print(min_cost)