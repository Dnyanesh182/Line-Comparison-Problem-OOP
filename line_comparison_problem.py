import math
from pydantic import BaseModel


class PointModel(BaseModel):
    x: float
    y: float


class Shape:
    def display_type(self) -> str:
        return f"Shape type: {self.__class__.__name__}"


class Point:
    def __init__(self, x: float, y: float) -> None:
        validated_point = PointModel(x=x, y=y)
        self.__x: float = validated_point.x
        self.__y: float = validated_point.y

    def get_x(self) -> float:
        return self.__x

    def get_y(self) -> float:
        return self.__y

    def display(self) -> str:
        return f"Point(x={self.__x}, y={self.__y})"


class Line(Shape):
    line_count: int = 0

    def __init__(self, start_point: Point, end_point: Point) -> None:
        self.__start_point: Point = start_point
        self.__end_point: Point = end_point
        Line.line_count += 1

    def get_start_point(self) -> Point:
        return self.__start_point

    def get_end_point(self) -> Point:
        return self.__end_point

    def calculate_length(self) -> float:
        return math.sqrt(
            (self.__end_point.get_x() - self.__start_point.get_x()) ** 2
            + (self.__end_point.get_y() - self.__start_point.get_y()) ** 2
        )

    def compare_length(self, other_line: "Line") -> str:
        current_length: float = self.calculate_length()
        other_length: float = other_line.calculate_length()

        if current_length > other_length:
            return "Line 1 is greater than Line 2"
        if current_length < other_length:
            return "Line 1 is less than Line 2"
        return "Line 1 is equal to Line 2"

    def display(self) -> str:
        return (
            f"{self.display_type()}, "
            f"start={self.__start_point.display()}, "
            f"end={self.__end_point.display()}, "
            f"length={self.calculate_length():.2f}"
        )

    @classmethod
    def get_line_count(cls) -> int:
        return cls.line_count


def main() -> None:
    line1: Line = Line(Point(1, 2), Point(7, 8))
    line2: Line = Line(Point(0, 0), Point(3, 4))

    print(line1.display())
    print(line2.display())
    print(line1.compare_length(line2))
    print(f"Total lines created: {Line.get_line_count()}")


if __name__ == "__main__":
    main()