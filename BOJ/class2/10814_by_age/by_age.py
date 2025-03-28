# test = [(1,'ss'),(1,'aa')]
# print(test.index(test[0]))
# print(test[0][0])

N = int(input())
name_list =[]
for _ in range(N):
    age, name = input().split()
    name_list.append((int(age), name))  # 나이를 정수로 변환!
# 나이를 문자열로 받아와서 비교가 제대로 안됨
# name_list = [tuple(map(str,input().split())) for _ in range(N)]
# name_list.sort(key= lambda x : (x[0][0],x.index(x[0])), reverse=True)
name_list.sort(key= lambda x : (x[0]))
for name in name_list:
    print(" ".join(map(str, name)))



# 21 Junkyu
# 21 Dohyun
# 20 Sunyoung
# 21 JJ
# 21 JA