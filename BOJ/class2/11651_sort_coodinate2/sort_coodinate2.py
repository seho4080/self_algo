N = int(input())
coodinate_list = [tuple(map(int,input().split())) for _ in range(N)]
# print(coodinate_list)
coodinate_list.sort(key = lambda x : (x[1], x[0]) )
# print(coodinate_list)
for tuple1 in coodinate_list:
    print(" ".join(map(str, tuple1)))