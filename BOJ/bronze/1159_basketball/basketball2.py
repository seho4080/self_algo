import sys 
sys.stdin = open("inpu.txt")

N = int(input())

# 이름 리스트
# name_list = [str(input().split()) for _ in range(N)]
name_list =[]
last_name_dict={}
# 5개가 넘는 성
last_name = []

for _ in range(N):
    name = str(input())
    name_list.append(name)
    last_name_dict[name[0]]=0



for i in range(len(name_list)):
    last_name_dict[name_list[i][0]]+=1

for key,value in last_name_dict.items():
    if value>=5:
        last_name.append(key)

last_name = sorted(last_name)



if last_name:
    print("".join(last_name))
else:
    print("PREDAJA")
