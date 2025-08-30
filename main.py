# Car Crossing Game.

from turtle import Screen
import time
from player import Player
from score import Scoreboard
from cars import Car

screen = Screen()
screen.setup(600, 600)
screen.bgcolor("black")
screen.tracer(0)

player = Player()
car = Car()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(player.go_up, "Up")


game_on = True
while game_on:
    time.sleep(0.1)
    car.new_car()
    car.move_car()
    screen.update()

    if car.check_collision(player) == True:
        print("You Lost!")
        scoreboard.you_lost()
        game_on = False

    if player.ycor() > 260:
        player.reached()
        scoreboard.level += 1
        scoreboard.clear()
        scoreboard.write_score()
        car.new_level()


screen.exitonclick()
