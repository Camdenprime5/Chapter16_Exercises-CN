#!/usr/bin/env python3

from point import Point
import turtle


class Circle:
    """Represents a circle."""

    def __init__(
        self,
        radius,
        center: Point,
        t: turtle.Turtle = None
    ):
        self.t = t if t else turtle.Turtle()
        self.radius = radius
        self.center = center

    def draw(self):
        start_y = self.center.y - self.radius

        self.t.penup()
        self.t.goto(self.center.x, start_y)
        self.t.pendown()

        self.t.circle(self.radius)

    def __str__(self):
        return f"Circle({self.radius}, {self.center})"

    def __getstate__(self):
        state = self.__dict__.copy()
        del state["t"]
        return state


def main():
    screen = turtle.Screen()
    screen.bgcolor("white")
    screen.setup(width=600, height=600)

    turt = turtle.Turtle()
    turt.speed(5)
    turt.clear()

    circle1 = Circle(
        50,
        Point(-20, -20),
        t=turt
    )

    print(circle1)
    circle1.draw()

    turtle.exitonclick()


if __name__ == "__main__":
    main()