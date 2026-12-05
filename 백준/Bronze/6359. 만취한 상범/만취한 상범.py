T = int(input())
for _ in range(T):
    n = int(input())
    rooms = [False] * (n+1)

    cnt = 0
    for i in range(1, n+1):
        if (i*i <= n):
            cnt += 1
    print(cnt)
