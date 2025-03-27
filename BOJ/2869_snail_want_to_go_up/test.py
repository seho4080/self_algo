A, B, V = map(int, input().split())

divdie = A-B
start = V-A
# print(1//4)
if start%divdie ==0:
    print((start//divdie) + 1 )
else:
    print((start//divdie) + 2)