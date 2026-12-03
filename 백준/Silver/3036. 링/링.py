import math

N = int(input())
rings = list(map(int, input().strip().split()))

answer = []
for i in range(1, N):
    num = math.gcd(rings[0], rings[i])
    p = rings[0] // num
    q = rings[i] // num
    result = str(p) + '/' + str(q)
    answer.append(result)
print(*answer, sep='\n')