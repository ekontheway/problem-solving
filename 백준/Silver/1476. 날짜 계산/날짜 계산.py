E, S, M = map(int, input().strip().split())
answer = 0
for year in range(1, 7981):
    x = (year-1) % 15 + 1
    y = (year-1) % 28 + 1
    z = (year-1) % 19 + 1

    if (x == E and y == S and z == M):
        answer = year
        break
print(answer)
