import turtle
import math
turtle.shape('turtle')
def eight(r):
    phi = 0.1
    while phi <= 2*math.pi:
        turtle.goto(r*math.cos(phi)-r,r*math.sin(phi))
        phi += 0.1
    phi = -math.pi-0.1
    while phi >= -3*math.pi:
        turtle.goto(r*math.cos(phi)+r,r*math.sin(phi))
        phi -= 0.1
for i in range(10):
    eight(50+10*i)




turtle.mainloop()
