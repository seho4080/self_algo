N = int(input())

switch = [list(map(int, input().split()))]

M = int(input())


def boy(switch, num):
    i = 1
    while num < len(switch):
        i += 1
        if switch[num] == 1:
            switch[num] = 0
        else:
            switch[num] = 1
        num = num * i


def girl(switch, num):
    pass
    left, right = num - 1, num + 1
    essential = num
    start, end = 0, 0
    flag = True
    while flag:
        if left >= 0 and right < len(switch) and switch[left] == switch[right]:
            left -= 1
            right += 1
            start = left
            end = right
        else:
            flag = False
    if start == 0:
        if switch[essential] == 1:
            switch[essential] = 0
        else:
            switch[essential] = 1
    else:
        for i in range(start, end):
            if switch[i] == 1:
                switch[i] = 0
            else:
                switch[i] = 1


for _ in range(M):
    sex, num = map(int, input().split())

    if sex == 1:
        boy(switch, num)
    else:
        girl(switch, num)
