N, d, k, c = map(int, input().strip().split())
answer = 0

sushis = [int(input()) for _ in range(N)]
cnt = [0] * (d+1)
st, en = 0, k-1

for s in sushis[st:st+k]:
    cnt[s] += 1
size = len(set(sushis[st:st+k]))
answer = size
if c not in sushis[st:st+k]:
    answer += 1

for i in range(N):
    if (cnt[sushis[st]] == 1):
        size -= 1
    cnt[sushis[st]] -= 1

    if (cnt[sushis[(en+1) % N]] == 0):
        size += 1
    cnt[sushis[(en+1) % N]] += 1

    tmp = size
    if (cnt[c] == 0):
        tmp += 1
    answer = max(answer, tmp)

    st += 1
    en += 1

print(answer)
