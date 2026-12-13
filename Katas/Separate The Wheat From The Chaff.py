def wheat_from_chaff(values):
    result = values.copy()

    left = 0
    right = len(result) - 1

    while left < right:
        if result[left] < 0:
            left += 1
        elif result[right] > 0:
            right -= 1
        else:
            result[left], result[right] = result[right], result[left]
            left += 1
            right -= 1

    return result