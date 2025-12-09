import pygame
from pygame.draw import *

pygame.init()

FPS = 30
screen = pygame.display.set_mode((700, 1000))
screen.fill((255,239,217))
def background():
    polygon(screen, (255,250,217), [(0,330),(700,335)], 200)
    polygon(screen, (255,187,187), [(0,500),(700,555)], 200)
    polygon(screen, (188,143,143), [(0,900),(700,905)], 300)
def dif_mountain():
    polygon(screen, (184,67,23), [(0,900),(0,650),(100,605),(150,556),(200,565),(250,626),(300,605),(350,707),(400,749),(450,695),(500,635),(550,395),(600,690),(650,637),(700,569),(730,850)])
    ellipse(screen, (184,67,23), (95,700,400,100))
    ellipse(screen, (184,67,23), (110,540,150,200))
    ellipse(screen, (184,67,23), (570,620,250,200))
def easy_mountain(y):
    polygon(screen, (176,196,222), [(0,y),(0,y-50),(100,y-135),(150,y-175),(200,y-185),(250,y-124),(300,y-215),(350,y-93),(400,y-101),(450,y-215),(500,y-215),(550,y-155),(600,y-160),(650,y-183),(700,y-151),(730,y-50)])
def sun(x,y,r):
    circle(screen, (255, 235,100), (x, y), r)
def bird(x1,y1,w,h):
    polygon(screen, (0,0,0), [(x1-w,y1-h),(x1,y1)],10)
    polygon(screen, (0,0,0), [(x1+w,y1-h),(x1,y1)],10)
background()
easy_mountain(750)
easy_mountain(550)
dif_mountain()
sun(150,190,75)
bird(300,200,30,20)
bird(590,110,30,20)
bird(580,190,30,20)
pygame.display.update()
clock = pygame.time.Clock()
finished = False

while not finished:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            finished = True

pygame.quit()
