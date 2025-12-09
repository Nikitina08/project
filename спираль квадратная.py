import turtle
turtle.shape('turtle')
a = 10
turtle.forward(a)
for i in range(20):
    turtle.left(90)
    turtle.forward(a+i*a)
turtle.mainloop()
