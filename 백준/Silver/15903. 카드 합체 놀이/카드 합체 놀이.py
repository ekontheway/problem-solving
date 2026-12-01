n, m = map(int, input().strip().split())
lst = list(map(int, input().strip().split()))

for _ in range(m):
    lst.sort()
    z = lst[0] + lst[1]
    lst[0], lst[1] = z, z

print(sum(lst))
