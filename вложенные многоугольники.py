import turtle
import math
turtle.shape('turtle')

def figure (r,n):
    R = r
    a = 2*r*math.sin(math.pi/n)
    turtle.penup()
    turtle.forward(r)
    turtle.left(180-((n-2)*90/n))
    turtle.pendown()
    for i in range(n):
        turtle.forward(a)
        turtle.left(180-(n-2)*180/n)
    turtle.left((n-2)*90/n)
    turtle.penup()
    turtle.forward(r)
    turtle.right(180)
r1 = 10
n = 3
for i in range(1,11):
    r = r1*i
    figure(r,n)
    n+=1

turtle.mainloop()
    
    
        
        
