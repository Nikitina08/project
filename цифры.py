import turtle
turtle.shape('turtle')
k = [[0,0],[0,50],[0,100],[50,0],[50,50],[50,100]]
def a(m):
    turtle.goto(k[0][0]+m,k[0][1])
def b(m):
    turtle.goto(k[1][0]+m,k[1][1])
def c(m):
    turtle.goto(k[2][0]+m,k[2][1])
def d(m):
    turtle.goto(k[3][0]+m,k[3][1])
def e(m):
    turtle.goto(k[4][0]+m,k[4][1])
def f(m):
    turtle.goto(k[5][0]+m,k[5][1])
    
def zero(g):
    global a,b,c,d,f
    a(g)
    turtle.pendown()
    c(g)
    f(g)
    d(g)
    a(g)
def one(g):
    global a,b,c,d,f
    b(g)
    turtle.pendown()
    f(g)
    d(g)
def two(g):
    global a,b,c,d,f
    c(g)
    turtle.pendown()
    f(g)
    e(g)
    a(g)
    d(g)
def three(g):
    global a,b,c,d,f
    c(g)
    turtle.pendown()
    f(g)
    b(g)
    e(g)
    a(g)
def four(g):
    global a,b,c,d,f
    c(g)
    turtle.pendown()
    b(g)
    e(g)
    f(g)
    d(g)
def five(g):
    global a,b,c,d,f
    f(g)
    turtle.pendown()
    c(g)
    b(g)
    e(g)
    d(g)
    a(g)
def six(g):
    global a,b,c,d,f
    f(g)
    turtle.pendown()
    b(g)
    a(g)
    d(g)
    e(g)
    b(g)
def seven(g):
    c(g)
    turtle.pendown()
    f(g)
    b(g)
    a(g)
def eight(g):
    a(g)
    turtle.pendown()
    b(g)
    e(g)
    f(g)
    b(g)
    e(g)
    d(g)
def nine(g):
    a(g)
    turtle.pendown()
    e(g)
    f(g)
    c(g)
    b(g)
    e(g)
W = input().split()
print(W)
for i in range(6):
    g = 70*i
    turtle.penup()
    if W[i] == '0':
        zero(g)
    if W[i] == '1':
        one(g)
    if W[i] == '2':
        two(g)
    if W[i] == '3':
        three(g)
    if W[i] == '4':
        four(g)
    if W[i] == '5':
        five(g)
    if W[i] == '6':
        six(g)
    if W[i] == '7':
        seven(g)
    if W[i] == '8':
        eight(g)
    if W[i] == '9':
        nine(g)
    
        
    

    
    
    
