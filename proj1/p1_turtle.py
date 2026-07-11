import os
os.environ["TK_SILENCE_DEPRECIATION"] = "1"

import turtle
# credit: https://docs.python.org/3/library/turtle.html, files code that says turtle on canvas, https://www.geeksforgeeks.org/python/turtle-programming-python/
#

import _tkinter
print("version {tkinter.TkVersion}")

def move_to(t, x, y):
   t.penup()
   t.goto(x, y)
   t.pendown()

def draw_circle(t, x, y, radius, fill, outline="black"):
   t.pencolor(outline)
   t.fillcolor(fill)
   move_to(t, x, y - radius)
   t.setheading(0)
   t.begin_fill()
   t.circle(radius)
   t.end_fill()

def draw_oval(t, x, y, r_big, r_small, fill, outline="black", heading=0):
   t.pencolor(outline)
   t.fillcolor(fill)
   move_to(t, x, y)
   t.setheading(heading)

   t.begin_fill()
   for _ in range(2):
       t.circle(r_big, 60)
       t.circle(r_small, 120)
   t.end_fill()

def draw_triangle(t, x, y, size, fill, outline="black", heading=0):
   t.pencolor(outline)
   t.fillcolor(fill)
   move_to(t, x, y)
   t.setheading(heading)

   t.begin_fill()
   for _ in range(3):
       t.forward(size)
       t.left(120)
   t.end_fill()

# duck parts

def body(t):
   # main body
   draw_oval(t, x=-20, y=-250, r_big=130, r_small=110, fill="pink")

   # wing (triangle inside the body)
   draw_triangle(t, x=-20, y=-180, size=80, fill="orange", heading=50)

def head(t):
   draw_circle(t, x=20, y=0, radius=70, fill="pink")

def beak(t):
   draw_triangle(t, x=80, y=-10, size=55, fill="orange", heading=60)

def face(t):
   draw_circle(t, x=40, y=30, radius=11, fill="white", outline="white")
   draw_circle(t, x=40, y=30, radius=5, fill="black", outline="black")

def legs(t):
   t.pensize(7)
   t.pencolor("orange")
   start_y = -250
   legg = 50

   # left leg
   move_to(t, -40, start_y)
   t.setheading(-90)
   t.forward(legg)

   for angle in (-35, 0, 35):
       t.backward(12)
       t.setheading(angle)
       t.forward(34)
       t.backward(34)
       t.setheading(-90)
       t.forward(12)

   # right leg
   move_to(t, 12, start_y)
   t.setheading(-90)
   t.forward(legg)

   for angle in (-35, 0, 35):
       t.backward(12)
       t.setheading(angle)
       t.forward(34)
       t.backward(34)
       t.setheading(-90)
       t.forward(12)

   t.pensize(2)
   t.pencolor("black")

# Details

# blush

def blush(t):
   draw_circle(t, x=30, y=-20, radius=18, fill="light blue", outline="light blue")

# crown

def crown(t, x=20, y=60, spikes=8, size=10, color="gold"):
    t.pencolor("black")
    t.fillcolor("gold")

    spacing = size + 0.5
    start_x = x - (spikes-0.5) * spacing / 2

    for i in range(spikes):
        spike_x = start_x + i * spacing
        spike_y = y
        move_to(t, spike_x, spike_y)
        t.setheading(0) 
        t.begin_fill()
        for _ in range(3):
            t.forward(size)
            t.left(120)
        t.end_fill()

# duck hatching out of shell

def broken_shell(t, x, y, r_big, r_small, jagged=8, color="white", outline="black"):
    t.pencolor(outline)
    t.fillcolor(color)
    move_to(t, x - r_big, y + r_small) 

    t.setheading(0)
    t.begin_fill()

    for i in range(jagged):
        t.left(30)
        t.forward((2 * r_big) / jagged / 2)
        t.right(60)
        t.forward((2 * r_big) / jagged / 2)
        t.left(30)

    t.setheading(-90)
    t.circle(r_big * -1, 180)  
    t.setheading(180)
    t.end_fill()

def draw_scene(t):
   body(t)
   head(t)
   beak(t)
   face(t)
   legs(t)
   blush(t)
   crown(t, x=18, y=60, spikes=5, size=15, color="gold")
   broken_shell(t, x=20, y=-285, r_big=120, r_small=150, jagged=10, color="white")
   t.hideturtle()

def main():
   screen = turtle.Screen()
   screen.title("duckie")
   screen.bgcolor("purple")
   t = turtle.Turtle()
   t.speed(0)
   draw_scene(t)
   turtle.done()

if __name__ == "__main__":
   main()

turtle.screen.mainloop()