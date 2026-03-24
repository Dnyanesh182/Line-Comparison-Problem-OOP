import math


class Point:
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def display(self) -> str:
        return f"Point(x={self.x}, y={self.y})"


class Line:
    def __init__(self, start_point: Point, end_point: Point) -> None:
        self.start_point = start_point
        self.end_point = end_point

    def calculate_length(self) -> float:
        return math.sqrt(
            (self.end_point.x - self.start_point.x) ** 2 +
            (self.end_point.y - self.start_point.y) ** 2
        )

    def display(self) -> str:
        return (
            f"Line(start={self.start_point.display()}, "
            f"end={self.end_point.display()}, "
            f"length={self.calculate_length():.2f})"
        )


def main() -> None:
    point1 = Point(1, 2)
    point2 = Point(4, 6)

    line1 = Line(point1, point2)
    print(line1.display())


if __name__ == "__main__":
    main()