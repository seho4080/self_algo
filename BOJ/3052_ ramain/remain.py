num_list = [int(input()) for _ in range(10)]
set_list = set()

for i in range(len(num_list)):

    set_list.add(num_list[i]%42)

print(len(set_list))
