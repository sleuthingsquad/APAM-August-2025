from turtle import Turtle
import random
COLORS = ["red", "orange", "yellow", "blue", "green"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 2


class Car(Turtle):
    def __init__(self):
        super().__init__()
        self.all_cars = []
        self.move_by = STARTING_MOVE_DISTANCE

    def new_car(self):
        prob = random.randint(1, 5)
        if prob == 3:
            new_car = Turtle()
            new_car.shape("square")
            new_car.penup()
            new_car.shapesize(stretch_wid=1, stretch_len=2, outline=None)
            new_car.goto(300, random.randint(-250, 250))
            new_car.color(COLORS[random.randint(0, 4)])
            new_car.collision = False

            self.all_cars.append(new_car)

    def move_car(self):
        for car in self.all_cars:
            car.backward(self.move_by)

    def new_level(self):
        self.move_by += MOVE_INCREMENT

    def check_collision(self, user):
        for car in self.all_cars:
            if car.distance(user) < 20:
                return True
