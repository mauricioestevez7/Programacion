def remove_parentheses(st):
    result = ""
    depth = 0

    for char in st:
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
        elif depth == 0:
            result += char

    return result