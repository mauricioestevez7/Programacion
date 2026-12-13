def many_horse(x: int, y: int, n: int) -> int:
    positions = {(x, y)}

    moves = [
        (2, 1), (2, -1),
        (-2, 1), (-2, -1),
        (1, 2), (1, -2),
        (-1, 2), (-1, -2)
    ]

    for _ in range(n):
        new_positions = set()

        for px, py in positions:
            for dx, dy in moves:
                nx = px + dx
                ny = py + dy

                if 1 <= nx <= 8 and 1 <= ny <= 8:
                    new_positions.add((nx, ny))

        positions = new_positions

    return len(positions)