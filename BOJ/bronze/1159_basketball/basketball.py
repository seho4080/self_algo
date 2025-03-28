import sys 
sys.stdin = open("inpu.txt")

N = int(input())

# 이름 리스트
# name_list = [str(input().split()) for _ in range(N)]
name_list =[]
for _ in range(N):
    name_list.append(str(input()))
temp_dict={}


# 중복없앤 성
temp_set = set()
# 5개가 넘는 성
last_name = []

for name in name_list:
    temp_set.update(name[0])

# 딕셔너리
temp_dict = dict.fromkeys(temp_set,0)

for i in range(len(name_list)):
    temp_dict[name_list[i][0]]+=1

for key,value in temp_dict.items():
    if value>=5:
        last_name.append(key)

last_name = sorted(last_name)





if last_name:
    print("".join(last_name))
else:
    print("PREDAJA")
