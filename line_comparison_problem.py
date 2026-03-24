class Point:
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def display(self) -> str:
        return f"Point(x={self.x}, y={self.y})"


def main() -> None:
    point1 = Point(3, 4)
    print(point1.display())


if __name__ == "__main__":
    main()