N = int(input())
answer = 0

lst = [int(input()) for _ in range(N)]
lst.reverse()

for st in range(N-1):
    en = st + 1

    while (lst[st] <= lst[en]):
        lst[en] -= 1
        answer += 1

print(answer)