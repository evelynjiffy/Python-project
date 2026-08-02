import turtle


screen = turtle.Screen()
screen.title("Beautiful Square")
screen.bgcolor("skyblue")


t = turtle.Turtle()
t.speed(3)
t.pensize(3)

t.fillcolor("coral")
t.pencolor("darkred")


t.begin_fill()
for _ in range(4):
 t.forward(150)
 t.left(90)
t.end_fill()


screen.exitonclick()