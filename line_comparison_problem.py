import math


class Point:
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def display(self) -> str:
        return f"Point(x={self.x}, y={self.y})"


class Line:
    line_count = 0

    def __init__(self, start_point: Point, end_point: Point) -> None:
        self.start_point = start_point
        self.end_point = end_point
        Line.line_count += 1

    def calculate_length(self) -> float:
        return math.sqrt(
            (self.end_point.x - self.start_point.x) ** 2
            + (self.end_point.y - self.start_point.y) ** 2
        )

    def compare_length(self, other_line: "Line") -> str:
        current_length = self.calculate_length()
        other_length = other_line.calculate_length()

        if current_length > other_length:
            return "Line 1 is greater than Line 2"
        if current_length < other_length:
            return "Line 1 is less than Line 2"
        return "Line 1 is equal to Line 2"

    def display(self) -> str:
        return (
            f"Line(start={self.start_point.display()}, "
            f"end={self.end_point.display()}, "
            f"length={self.calculate_length():.2f})"
        )

    @classmethod
    def get_line_count(cls) -> int:
        return cls.line_count


def main() -> None:
    line1 = Line(Point(1, 2), Point(7, 8))
    line2 = Line(Point(0, 0), Point(3, 4))

    print(line1.display())
    print(line2.display())
    print(line1.compare_length(line2))
    print(f"Total lines created: {Line.get_line_count()}")


if __name__ == "__main__":
    main()