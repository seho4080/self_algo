A, B, C = map(int, input().split())

# A는 고정비용 B = 생산비용 C = 판가

per_benefit = C-B
sales = 0
if B >= C:
    print(-1)
else:
    if A==0:
        print(1)
    else:
        sales = A //per_benefit
        sales += 1
        print(sales)