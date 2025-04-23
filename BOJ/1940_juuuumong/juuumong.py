N = int(input())
M = int(input())
ingredient = list(map(int, input().split()))

ingredient.sort()

left = 0
right = N-1
count = 0
# =을 넣으면 안됨
while left<right:
    # if ingredient[right]<=M:
        # break
    if ingredient[left]>=M:
        break
    if ingredient[left]+ingredient[right]==M:
        count +=1
        left +=1
        right-=1
    elif ingredient[left]+ingredient[right] < M:
        left+=1
    elif ingredient[left]+ingredient[right] > M:
        right-=1

print(count)