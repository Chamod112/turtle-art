import turtle
import colorsys

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Amazing Rotating Turtle Art")

t = turtle.Turtle()
t.speed(0)
t.width(2)
t.hideturtle()

turtle.colormode(1.0)

num_petals = 120
radius = 200

for i in range(num_petals):
    color = colorsys.hsv_to_rgb(i / num_petals, 1, 1)
    t.pencolor(color)

    t.circle(radius, 60)
    t.left(120)
    t.circle(radius, 60)

    t.left(360 / num_petals)
    radius -= 0.6

turtle.done()
