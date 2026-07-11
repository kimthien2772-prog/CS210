import turtle
import random
import math

'''
Visualizes the Monte Carlo method for estimating pi using turtle graphics.

The function simulates throwing random “darts” at a square dartboard
and displays each point using turtle. Darts that land inside the
unit circle are colored differently from those outside, illustrating
how the Monte Carlo method approximates pi.
'''

def mc_vis(num_darts: int):
    peppa = turtle.Turtle()
    wn = turtle.Screen()
    wn.setworldcoordinates(-2, -2, 2, 2)
    in_circle = 0
    peppa.speed('fastest')

    peppa.up()
    peppa.goto(-1, 0) # move to -1 on left
    peppa.down() # lower tail
    peppa.goto(1, 0) #draw line left to right
    peppa.up() # lift tail
    peppa.goto(0, 1) # move up to -1
    peppa.down() # lower tail
    peppa.goto(0, -1)

    peppa.up()


    for i in range(num_darts):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        d = math.sqrt(x**2 + y**2)
        peppa.goto(x, y)

        if d <= 1:
            in_circle += 1
            peppa.color('purple')
        else:
            peppa.color('pink')

        peppa.dot()
    turtle.done()
    pi = in_circle / num_darts * 4
    wn.exitonclick()

    return pi

mc_vis(5000)