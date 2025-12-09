import turtle
import math
turtle.shape('turtle')
k = 2
phi = 0
for i in range(1000):
    turtle.goto(k*phi*math.cos(phi),k*phi*math.sin(phi))
    phi += 0.1
turtle.mainloop()
