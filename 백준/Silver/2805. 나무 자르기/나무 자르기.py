N, M = map(int, input().split())
woods = list(map(int, input().split()))

start, end = 0, max(woods)
result = 0

while start <= end:
    mid = (start + end) // 2
    total = 0
    for w in woods:
        if w > mid:
            total += (w - mid)

    if total >= M:
        result = mid
        start = mid + 1
    else:
        end = mid -1

print(result)