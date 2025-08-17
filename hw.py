import turtle
turtle.Screen().bgcolor("orange")
turtle.Screen().setup(500,500)
p=turtle.Turtle()
s=4
l=80
a=360/s

for i in range(s):
    p.forward(s-l)
    p.right(a)

turtle.done()