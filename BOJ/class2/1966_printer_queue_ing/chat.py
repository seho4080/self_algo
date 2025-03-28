from collections import deque

T = int(input())
for _ in range(T):
    N, M = map(int, input().split())
    importance_list = list(map(int, input().split()))

    total_queue = deque((i, p) for i, p in enumerate(importance_list))
    count = 0

    while total_queue:
        current = total_queue.popleft()

        is_higher = False
        for doc in total_queue:
            if current[1] < doc[1]:
                is_higher = True
                break

        if is_higher:
            total_queue.append(current)
        else:
            count += 1
            if current[0] == M:
                print(count)
                break


from collections import deque, Counter

T = int(input())
for _ in range(T):
    N, M = map(int, input().split())
    priorities = list(map(int, input().split()))

    queue = deque((i, p) for i, p in enumerate(priorities))
    priority_counts = Counter(priorities)
    max_priority = max(priority_counts)  # 가장 높은 중요도
    count = 0

    while queue:
        idx, priority = queue.popleft()

        if priority < max_priority:
            queue.append((idx, priority))
        else:
            count += 1
            # 현재 문서 출력되었으니 count 줄임
            priority_counts[priority] -= 1
            if priority_counts[priority] == 0:
                # 현재 중요도 다 소진 → 다음 큰 중요도로 갱신
                priorities_left = [p for p in range(priority - 1, 0, -1) if priority_counts[p] > 0]
                max_priority = priorities_left[0] if priorities_left else 0

            if idx == M:
                print(count)
                break
