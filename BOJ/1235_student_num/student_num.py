# import sys
# sys.stdin = open("")

N = int(input())

student_num = []
for _ in range(N):
    student_num.append(list(map(int,input())))

# len(N)<=100
if N<10:
    start=1
if N>=10:
    start=2
if N>=100:
    start = 3
if N>=1000:
    start = 4

temp_student_num =[]

for i in range(N):
    temp_student_num.append(student_num[i][len(student_num[0])-start:])
# print(temp_student_num)

flag = True

while flag:
    # flag1 때문에 틀렸었음
    flag1 = False
    for j in range(len(temp_student_num)):
        if temp_student_num.count(temp_student_num[j])>1:
            temp_student_num =[]
            start+=1
            for i in range(N):
                temp_student_num.append(student_num[i][len(student_num[0])-start:])
            flag1 =True
    if flag1:
        continue
    else:
        flag = False

print(start)
