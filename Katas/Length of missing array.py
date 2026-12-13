def get_length_of_missing_array(array_of_arrays):
    if not array_of_arrays:
        return 0

    if any(not arr for arr in array_of_arrays):
        return 0

    lengths = sorted(len(arr) for arr in array_of_arrays)

    for i in range(len(lengths) - 1):
        if lengths[i + 1] - lengths[i] != 1:
            return lengths[i] + 1

    return 0