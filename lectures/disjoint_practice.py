N = 10
p = [0] * (N+1)
rank = [0] * (N+1)

def make_set(x):
    p[x]= x

# path compression 전
def find_set(x):
    if x == p[x]:
        return x
    find_set(p[x])

# path compression 후
# rank 랑 같이 쓰려면 rank를 건드려 줘야함
def find_set(x):
    if x != p[x]:
        p[x] = find_set(p[x])
        # rank[x] = rank[p[x]]-rank[x]
    return p[x]
# rank 전
def union(x,y):
    px = find_set(x)
    py = find_set(y)
    if px < py:
        p[py] = px
    else:
        p[px] = py

# rank 후
def union(x, y):
    px = find_set(x)
    py = find_set(y)
    if rank[px] > rank[py]:
        p[py] = px
    elif rank[px] < rank[py]:
        p[px] = py
    else:
        p[py] = px
        rank[px] += 1

# print("p", p)
# print("rank", rank)
for i in range(1,N+1):
    make_set(i)

union(2, 3)
print("p", p)
print("rank", rank)
union(3, 4)
print("p", p)
print("rank", rank)
union(2, 4)
print("p", p)
print("rank", rank)
union(2, 5)
print("p", p)
print("rank", rank)

union(1, 2)
print("p", p)
print("rank", rank)
find_set(2)
print("p", p)
print("rank", rank)