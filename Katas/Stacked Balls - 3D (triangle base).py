import math

def stack_height_3d(layers):
    if layers == 0:
        return 0

    return (layers - 1) * math.sqrt(2 / 3) + 1