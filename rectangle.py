#!/usr/bin/env python3

from line import Line
from point import Point
import turtle


class Rectangle:
    """Represents a rectangle."""

    def __init__(
        self,
        width,
        height,
        corner: Point,
        t: turtle.Turtle = None
    ):
        self.t = t if t else turtle.Turtle()
        self.width = width
        self.height = height
        self.corner = corner

    def make_points(self) -> tuple[Point]:
        p1 = self.corner
        p2 = p1.translated(self.width, 0)
        p3 = p2.translated(0, self.height)
        p4 = p3.translated(-self.width, 0)

        return p1, p2, p3, p4

    def make_lines(self) -> tuple[Line]:
        p1, p2, p3, p4 = self.make_points()

        return (
            Line(p1, p2, t=self.t),
            Line(p2, p3, t=self.t),
            Line(p3, p4, t=self.t),
            Line(p4, p1, t=self.t)
        )

    def draw(self):
        for line in self.make_lines():
            line.draw()

    def grow(self, dwidth, dheight):
        self.width += dwidth
        self.height += dheight

    def translate(self, dx, dy):
        self.corner.translate(dx, dy)

    # Exercise 4
    def midpoint(self) -> Point:
        return Point(
            self.corner.x + self.width / 2,
            self.corner.y + self.height / 2
        )

    # Exercise 5
    def make_cross(self) -> list[Line]:
        lines = self.make_lines()

        midpoints = []

        for line in lines:
            midpoints.append(line.midpoint())

        p1, p2, p3, p4 = midpoints

        return [
            Line(p1, p3, t=self.t),
            Line(p2, p4, t=self.t)
        ]

    def __str__(self):
        return f"Rectangle({self.width}, {self.height}, {self.corner})"

    def __getstate__(self):
        state = self.__dict__.copy()
        del state["t"]
        return state


def main():
    screen = turtle.Screen()
    screen.bgcolor("white")
    screen.setup(width=600, height=600)

    turt = turtle.Turtle()
    turt.speed(10)
    turt.clear()

    corner = Point(20, 20)

    rect1 = Rectangle(100, 50, corner, t=turt)

    print(rect1)
    rect1.draw()

    print(f"{rect1} midpoint: {rect1.midpoint()}")

    from copy import deepcopy

    rect2 = Rectangle(100, 50, corner, t=turt)

    rect3 = deepcopy(rect2)
    rect3.t = turt

    rect2.translate(50, 30)
    rect3.grow(100, 60)

    rect2.draw()
    rect3.draw()

    print(f"{rect2} midpoint: {rect2.midpoint()}")
    print(f"{rect3} midpoint: {rect3.midpoint()}")

    line1, line2 = rect3.make_cross()

    print(line1)
    print(line2)

    line1.draw()
    line2.draw()

    turtle.exitonclick()


if __name__ == "__main__":
    main()