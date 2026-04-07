import sys

input = sys.stdin.readline

MAXN = 200000
is_prime = [True] * MAXN
is_prime[0] = is_prime[1] = False

primes = []
for i in range(2, MAXN):
    if is_prime[i]:
        primes.append(i)
        for j in range(i * i, MAXN, i):
            is_prime[j] = False

t = int(input())
for _ in range(t):
    results = []
    n = int(input())
    for i in range(n):
        results.append(primes[i] * primes[i+1])

    print(*results)

