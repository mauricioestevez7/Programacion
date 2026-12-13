def pentagonal(n):
    if n <= 0:
        return -1

    return 1 + (5 * n * (n - 1)) // 2