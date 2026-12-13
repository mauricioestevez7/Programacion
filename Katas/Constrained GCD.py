from math import gcd

def solve(n, k):
    for g in range(n, 0, -1):
        if n % g != 0:
            continue

        total = n // g

        if total < k * (k + 1) // 2:
            continue

        numbers = list(range(1, k + 1))
        remaining = total - sum(numbers)

        numbers[-1] += remaining

        if len(set(numbers)) == k:
            if gcd(*numbers) == 1:
                return [x * g for x in numbers]

    return []