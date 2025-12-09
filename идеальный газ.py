from random import randint
import turtle

number_of_turtles = 100
steps_of_time_number = 1000
turtle.tracer(False)

pool = [turtle.Turtle(shape='circle') for i in range(number_of_turtles)]
for unit in pool:
    unit.penup()
    unit.setheading(randint(0,360))
    unit.goto(randint(-200, 200), randint(-200, 200))


for i in range(steps_of_time_number):
    for unit in pool:
        unit.forward(2)
        if abs(unit.ycor())>=400:
            unit.setheading(- unit.heading())
        if abs(unit.xcor())>=400:
            unit.setheading(180 - unit.heading())
    turtle.update()

