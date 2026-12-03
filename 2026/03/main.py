FILENAME = "input.txt"
TREE_CHAR = "#"


def get_input() -> list[list[str]]:
    grid = list()

    with open(FILENAME) as file:
        for row in file.readlines():
            grid.append(row.strip())

    return grid


def gather_tree_points(grid: list[list[str]]) -> list[tuple[int, int]]:
    points = list()

    for row_index in range(len(grid)):
        for col_index in range(len(grid[0])):
            if grid[row_index][col_index] == TREE_CHAR:
                points.append((row_index, col_index))

    return points


def part_1():
    grid = get_input()
    result = 0

    points = gather_tree_points(grid)
    point_set = set(points)

    for p0 in points:
        for p1 in points:
            r0, c0 = p0
            r1, c1 = p1

            dr = r1 - r0
            dc = c1 - c0

            r2, c2 = r1 + dc, c1 - dr
            r3, c3 = r2 - dr, c2 - dc

            if r0 == r1 and c0 < c1 and (r2, c2) in point_set and (r3, c3) in point_set:
                result += 1

    print(f"Answer is {result}")


def part_2():
    grid = get_input()
    result = 0

    points = gather_tree_points(grid)
    point_set = set(points)

    for p0 in points:
        for p1 in points:
            r0, c0 = p0
            r1, c1 = p1

            dr = r1 - r0
            dc = c1 - c0

            r2, c2 = r1 + dc, c1 - dr
            r3, c3 = r2 - dr, c2 - dc

            if r0 <= r1 and c0 < c1 and (r2, c2) in point_set and (r3, c3) in point_set:
                result += 1

    print(f"Answer is {result}")


if __name__ == "__main__":
    # part_1()
    # part_2()
    pass
