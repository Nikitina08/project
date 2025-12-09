import turtle
import math
turtle.shape('turtle')
r = 100
turtle.penup()
turtle.goto(r,0)
phi = 0.1
turtle.pendown()
while phi <= 2*math.pi:
    turtle.goto(r*math.cos(phi),r*math.sin(phi))
    phi += 0.1
turtle.mainloop()
