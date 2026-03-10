import turtle
turtle.Screen().bgcolor("white")
turtle.Screen().setup(600,600)
t = turtle.Turtle()
number_of_sides = 4
side_length = 200
angle = 90
for i in range (number_of_sides):
    t.forward(side_length)
    t.right(angle)
turtle.done()