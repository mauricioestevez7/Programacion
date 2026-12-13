def find_area(points):
    area = 0

    for i in range(len(points) - 1):
        x1 = points[i].X
        y1 = points[i].Y

        x2 = points[i + 1].X
        y2 = points[i + 1].Y

        area += (y1 + y2) * (x2 - x1) / 2

    return area