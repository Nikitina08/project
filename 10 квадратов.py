import turtle
turtle.shape('turtle')
for i in range(10):
    for g in range(4):
        turtle.forward(50+i*50)
        turtle.left(90)
    turtle.right(90)
    turtle.penup()
    turtle.forward(25)
    turtle.right(90)
    turtle.forward(25)
    turtle.right(180)
    turtle.pendown()
turtle.mainloop()
