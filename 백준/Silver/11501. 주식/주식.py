T = int(input())
for _ in range(T):
    N = int(input())
    days = list(map(int, input().strip().split()))

    answer = 0
    big = 0   

    for n in range(N-1, -1, -1):
        if (days[n] <= big):
            answer += big - days[n]
        else:
            big = days[n]

    print(answer)
