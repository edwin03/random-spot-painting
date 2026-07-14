import colorgram, random, turtle
from turtle import Turtle, Screen

# colors = colorgram.extract("dot-picture.jpg", 20)
# for rgbs in colors:
#     color_list.append((rgbs.rgb.r, rgbs.rgb.g, rgbs.rgb.b))

# print(color_list)

color_list = [(226, 225, 222), (206, 78, 6), (226, 219, 222), (8, 12, 48), (105, 192, 177), (228, 39, 65), (171, 192, 6), (216, 226, 219), (186, 134, 121), (133, 157, 187), (63, 105, 125), (175, 2, 119), (59, 171, 4), (24, 84, 64), (218, 221, 226), (120, 96, 1), (228, 201, 3), (3, 25, 128), (191, 45, 68), (188, 128, 135)]

turtle.colormode(255)

# def random_color():
#     r = random.randint(0, 255)
#     g = random.randint(0, 255)
#     b = random.randint(0, 255)
#     return (r, g, b)

tim = Turtle()
# tim.shape("turtle")
# tim.color('red')
# #timmy_the_turtle.fd(100)

# # for _ in range(10):
# #     tim.forward(10)
# #     #tim.right(90)
# #     tim.penup()
# #     tim.forward(10)
# #     tim.pendown()

# colors = ["lime green", "dark cyan", "magenta", "red", "blue"]
# angles = [0, 90, 180, 270]
# tim.pensize(1)
tim.speed("fastest")
tim.hideturtle()
tim.penup()
tim.seth(225)
tim.forward(300)
tim.seth(0)

for _ in range(10):
    for __ in range(10):
        tim.dot(20, random.choice(color_list))
        tim.fd(50)
    tim.seth(90)
    tim.fd(50)
    tim.seth(180)
    tim.fd(500)
    tim.seth(0)
# #     angle = 360/_
# #     for turns in range(_):
# #         tim.forward(100)
# #         tim.right(angle)

# # for _ in range (100):
# #     tim.color(random_color())
# #     tim.setheading(random.choice(angles))
# #     tim.forward(25)

# for _ in range (0, 360, 10):
#     tim.color(random_color())
#     tim.circle(100)
#     tim.setheading(_)


screen = Screen()
screen.exitonclick()