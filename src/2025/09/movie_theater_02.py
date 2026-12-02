""" AoC 2025 - Day 9 - Movie Theater - Part 2 Module """
from pathlib import Path

FILE_PATH = Path(__file__).with_name("data.txt")


def read_file_in() -> str:
    """ Read the input file"""
    with open(FILE_PATH, "r", encoding="UTF-8") as file:
        return file.read()


def format_data(data: str) -> list[list[str]]:
    """ Format the input data into a 2D list """
    return [line.split(',') for line in data.splitlines() if line]


def _point_is_inside(x: float, y: float,
                     vertices: list[tuple[int, int]]) -> bool:
    """Return whether a point is inside or on the polygon boundary."""
    inside = False

    for index, (start_x, start_y) in enumerate(vertices):
        end_x, end_y = vertices[(index + 1) % len(vertices)]

        if start_y == end_y and y == start_y and min(start_x, end_x) <= x <= max(start_x, end_x):
            return True
        if start_x == end_x and x == start_x and min(start_y, end_y) <= y <= max(start_y, end_y):
            return True

        if (start_y > y) != (end_y > y):
            crossing_x = start_x + (end_x - start_x) * \
                (y - start_y) / (end_y - start_y)
            if x < crossing_x:
                inside = not inside

    return inside


def _rectangle_is_inside(x_min: int, x_max: int, y_min: int, y_max: int,
                         vertices: list[tuple[int, int]]) -> bool:
    """Return whether every point in the rectangle is in the polygon."""
    if x_min == x_max or y_min == y_max:
        varying_min, varying_max = ((y_min, y_max) if x_min == x_max
                                    else (x_min, x_max))
        intersections = {varying_min, varying_max}

        for index, (start_x, start_y) in enumerate(vertices):
            end_x, end_y = vertices[(index + 1) % len(vertices)]
            if x_min == x_max:
                if start_x == end_x == x_min:
                    intersections.update((max(varying_min, min(start_y, end_y)),
                                          min(varying_max, max(start_y, end_y))))
                elif start_y == end_y and min(start_x, end_x) <= x_min <= max(start_x, end_x):
                    intersections.add(start_y)
            else:
                if start_y == end_y == y_min:
                    intersections.update((max(varying_min, min(start_x, end_x)),
                                          min(varying_max, max(start_x, end_x))))
                elif start_x == end_x and min(start_y, end_y) <= y_min <= max(start_y, end_y):
                    intersections.add(start_x)

        points = sorted(point for point in intersections
                        if varying_min <= point <= varying_max)
        samples = [float(point) for point in points]
        samples.extend((start + end) / 2 for start,
                       end in zip(points, points[1:]))
        if x_min == x_max:
            return all(_point_is_inside(x_min, sample, vertices) for sample in samples)
        return all(_point_is_inside(sample, y_min, vertices) for sample in samples)

    for index, (start_x, start_y) in enumerate(vertices):
        end_x, end_y = vertices[(index + 1) % len(vertices)]
        if start_x == end_x and x_min < start_x < x_max:
            if max(y_min, min(start_y, end_y)) < min(y_max, max(start_y, end_y)):
                return False
        elif start_y == end_y and y_min < start_y < y_max:
            if max(x_min, min(start_x, end_x)) < min(x_max, max(start_x, end_x)):
                return False

    center_x = (x_min + x_max) / 2
    center_y = (y_min + y_max) / 2
    return _point_is_inside(center_x, center_y, vertices)


def get_solution(data: list[list[str]]) -> int:
    """Find the largest rectangle fully contained by the tile polygon."""
    vertices = [(int(point[0]), int(point[1])) for point in data]
    candidates = []

    for index, (first_x, first_y) in enumerate(vertices):
        for second_x, second_y in vertices[index + 1:]:
            x_min, x_max = sorted((first_x, second_x))
            y_min, y_max = sorted((first_y, second_y))
            area = (x_max - x_min + 1) * (y_max - y_min + 1)
            candidates.append((area, x_min, x_max, y_min, y_max))

    candidates.sort(reverse=True)
    for area, x_min, x_max, y_min, y_max in candidates:
        if _rectangle_is_inside(x_min, x_max, y_min, y_max, vertices):
            return area

    return 0


def main():
    """ main """
    data = read_file_in()
    print(get_solution(format_data(data)))


if __name__ == "__main__":
    main()
