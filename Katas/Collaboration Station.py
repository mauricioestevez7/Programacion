def split_message(message, count):
    if count <= 0:
        return None

    if message is None:
        message = ""

    result = []

    for friend in range(count):
        secret = ""

        for i in range(len(message)):
            if i % count == friend:
                secret += message[i]
            else:
                secret += "-"

        result.append(secret)

    return result