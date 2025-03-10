import sys
sys.stdin = open("input.txt")

# 이걸 이제 DP로 최적화 해가야한다..
# 메모라이제이션을 써본다면?
def cal_max(product, max_val, size, start):
    global product_value
    temp_val = max_val

    if size <= N:
        max_val_list[size] = max(max_val_list[size], temp_val)
        product_value = max(temp_val, product_value)

    for i in range(start, len(product)):
        if size+product[i][0] > N+1:
            continue
        else:
            cal_max(product, temp_val + product[i][1], size+product[i][0], i+1)




T = int(input())


for tc in range(1, T+1):
    # N은 박스 크기
    # M은 상품 갯수
    N, M = map(int, input().split())
    product = []
    for _ in range(M):
        product.append(list(map(int, input().split())))

    # print(product)

    max_val1 = 0
    start_size = 0
    product_value = 0
    max_val_list = [0] * (N+1)
    max_val = cal_max( product, max_val1, start_size, 0)
    # print(product_value)
    # print(max_val_list)
    print(f'#{tc} {max(max_val_list)}')