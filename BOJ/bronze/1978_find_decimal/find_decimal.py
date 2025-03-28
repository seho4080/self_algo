N = int(input())

def check_decimal(dc):
    global count
    if dc ==2:
        count+=1
        return
    i = 2
    while i*i<=dc:
        if dc%i==0:
            return
        i+=1
    count += 1


decimal_candidates= list(map(int,input().split()))

count = 0

for decimal_candidate in decimal_candidates:
    if decimal_candidate==0 or decimal_candidate ==1:
        continue
    check_decimal(decimal_candidate)

print(count)
