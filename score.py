from turtle import Turtle

FONT = ("Courier", 30, "normal")


class Scoreboard (Turtle):
    def __init__(self):
        super().__init__()

        self.color("white")
        self.level = 1
        self.penup()
        self.hideturtle()
        self.write_score()

    def write_score(self):
        self.goto(-200, 250)
        self.write(f"Level: {self.level}", FONT)

    def you_lost(self):
        self.goto(0, 0)
        self.write("You Lost!", FONT)
