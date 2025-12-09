import turtle
import math
turtle.shape('turtle')
def circle(r,x1,y1):
    turtle.penup()
    turtle.goto(x1+r,y1)
    phi = 0.1
    turtle.pendown()
    while phi <= 2.1*math.pi:
        turtle.goto(x1+r*math.cos(phi),y1+r*math.sin(phi))
        phi += 0.1
circle(100,0,0)
circle(100,0,-200)
circle(100,100*math.cos(math.pi/6),-50)
circle(100,100*math.cos(math.pi/6),-150)
circle(100,-100*math.cos(math.pi/6),-50)
circle(100,-100*math.cos(math.pi/6),-150)

turtle.mainloop()

