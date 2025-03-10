M = 10
K = [[1,5],[1,2],[3,4],[5,6]]

# for m in range(M):
#     for k in range(len(K)):
#         if k ==1:
#             K.pop()
#         print(k)

K = [[1, 5], [1, 2], [3, 4], [5, 6]]
a,b = K[1]
K[1]= a+1,a+2

print(K)

abab = [[1,2],[2,3]]

b =[]
print(abab)
b.append(abab[1])
abab[1]=[1]
print(b)
print(abab)