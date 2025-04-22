from collections import deque
'''
지도 한변 5 <= n <= 10
사과 개수 2 <= m <= 10
'''
# 우회전
direction = [(0, 1), (1, 0), (0, -1), (-1, 0)]
 
def minturn(sr, sc, sd, tr, tc):
    # 최소 횟수, 방향
    turn = [[[-1, -1] for _ in range(n)] for _ in range(n)]
    turn[sr][sc][0], turn[sr][sc][1] = 0, sd
 
    queue = deque([(sr, sc, sd, 0)])
 
    while queue:
        cr, cc, cd, cturn = queue.popleft()
 
        for i in range(0, 4):
            nd = (cd + i) % 4
            nr, nc = cr + direction[nd][0], cc + direction[nd][1]
 
            if nr < 0 or nr >= n or  nc < 0 or nc >= n:
                continue
 
            if turn[nr][nc][0] == -1:
                turn[nr][nc][0] = cturn + i
                turn[nr][nc][1] = nd
                queue.append((nr, nc, nd, cturn + i))
 
            else:
                comp = cturn + i
                if comp < turn[nr][nc][0]:
                    turn[nr][nc][0] = comp
                    turn[nr][nc][1] = nd
                    queue.append((nr, nc, nd, comp))
 
    return turn[tr][tc][0], turn[tr][tc][1]
 
 
 
T = int(input())
 
for tc in range(1, T+1):
    n = int(input())
 
    apples = []
    for r in range(n):
        row = list(map(int, input().split()))
        for c in range(n):
            if row[c]:
                apples.append((r, c, row[c]))
                row[c] = 0
 
 
 
 
    apples.sort(key = lambda x : x[2])
    sr, sc, sd = 0, 0, 0
    result = 0
    for x, y, order in apples:
        # 턴 횟수와 방향
        aa, di = minturn(sr, sc, sd, x, y)
        result += aa
        sr, sc, sd = x, y, di
 
    print(f"#{tc} {result}")
