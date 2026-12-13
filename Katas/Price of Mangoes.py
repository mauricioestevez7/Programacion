def mango(quantity, price):

    free_mangoes = quantity // 3
    paid_mangoes = quantity - free_mangoes
    total = paid_mangoes * price

    return total