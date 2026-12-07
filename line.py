#!/usr/bin/env python3

import turtle
from point import Point


class Line:
    def __init__(self, p1, p2, t: turtle.Turtle = None):
        self.t = t if t else turtle.Turtle()
        self.p1 = p1
        self.p2 = p2

    def jumpto(self):
        self.t.penup()
        self.t.goto(self.p1.x, self.p1.y)
        self.t.pendown()

    def draw(self):
        self.jumpto()
        self.t.goto(self.p2.x, self.p2.y)

    # Exercise 3
    def midpoint(self) -> Point:
        return Point(
            (self.p1.x + self.p2.x) / 2,
            (self.p1.y + self.p2.y) / 2
        )

    def __str__(self):
        return f"Line({self.p1}, {self.p2})"

    # Exercise 2
    def __eq__(self, other):
        return (
            self.p1 == other.p1 and self.p2 == other.p2
        ) or (
            self.p1 == other.p2 and self.p2 == other.p1
        )

    def __getstate__(self):
        state = self.__dict__.copy()
        del state["t"]
        return state


def main():
    screen = turtle.Screen()
    screen.bgcolor("white")
    screen.setup(width=600, height=600)

    turt = turtle.Turtle()
    turt.clear()

    line1 = Line(Point(10, 10), Point(100, 100), t=turt)
    line1.draw()

    line2 = Line(Point(100, 100), Point(10, 10), t=turt)
    print(line1 == line2)  # True

    line3 = Line(Point(101, 100), Point(10, 10), t=turt)
    print(line1 == line3)  # False

    line4 = Line(Point(3, 0), Point(9, 0), t=turt)
    line5 = Line(Point(0, 3), Point(0, 9), t=turt)
    line6 = Line(Point(3, 3), Point(9, 9), t=turt)

    print(line4.midpoint())
    print(line5.midpoint())
    print(line6.midpoint())

    turtle.exitonclick()


if __name__ == "__main__":
    main()