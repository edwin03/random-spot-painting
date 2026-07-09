from turtle import Turtle, Screen
import random, turtle

turtle.colormode(255)

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return (r, g, b)

tim = Turtle()
tim.shape("turtle")
tim.color('red')
#timmy_the_turtle.fd(100)

# for _ in range(10):
#     tim.forward(10)
#     #tim.right(90)
#     tim.penup()
#     tim.forward(10)
#     tim.pendown()

colors = ["lime green", "dark cyan", "magenta", "red", "blue"]
angles = [0, 90, 180, 270]
tim.pensize(1)
tim.speed("fastest")

# for _ in range(3, 11):
#     tim.color(random.choice(colors))
#     angle = 360/_
#     for turns in range(_):
#         tim.forward(100)
#         tim.right(angle)

# for _ in range (100):
#     tim.color(random_color())
#     tim.setheading(random.choice(angles))
#     tim.forward(25)

for _ in range (0, 360, 5):
    tim.color(random_color())
    tim.circle(100)
    tim.setheading(_)

screen = Screen()
screen.exitonclick()