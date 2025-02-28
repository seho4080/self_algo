p = [0]*(N+1)

def make_set(x):
    p[x] = x
# [num for num in range]

# def find_set(x):
#     if x ==p[x]:
#         return x
#     return find_set(p[x])

def find_set(x):
    if x != p[x]:
        p[x]=find_set(p[x])
    return p[x]

def union(x, y):
    px = find_set(x)
    py = find_set(y)

    if px < py:
        p[py] = px
    else:
        p[px] = py
        

