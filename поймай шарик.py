import pygame
import math
import random
import sys

pygame.init()
W, H = 1200, 900
screen = pygame.display.set_mode((W, H))
clock = pygame.time.Clock()
FPS = 60

#цвета 
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
COLORS = [(255, 0, 0), (0, 255, 0), (0, 0, 255),
          (255, 255, 0), (255, 0, 255), (0, 255, 255)]

#игровые константы 
BALL_N = 5          # шариков на экране
BALL_MIN_R, BALL_MAX_R = 15, 40
SQUARE_SIDE = 40
SQUARE_SPEED_X = 3
SQUARE_SCORE = 5    # очков за квадрат
BALL_SCORE = 1      # очков за шарик

font = pygame.font.Font(None, 36)
score = 0

#классы 
class Ball:
    def __init__(self):
        self.r = random.randint(BALL_MIN_R, BALL_MAX_R)
        self.x = random.randint(self.r, W - self.r)
        self.y = random.randint(self.r, H - self.r)
        self.vx = random.uniform(-3, 3)
        self.vy = random.uniform(-3, 3)
        self.color = random.choice(COLORS)
        self.score_value = BALL_SCORE

    def update(self):
        self.x += self.vx
        self.y += self.vy
        if self.x - self.r < 0 or self.x + self.r > W:
            self.vx *= -1
        if self.y - self.r < 0 or self.y + self.r > H:
            self.vy *= -1

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.r)

    def collide(self, mx, my):
        return (self.x - mx)**2 + (self.y - my)**2 <= self.r**2


class Square:
    def __init__(self):
        self.side = SQUARE_SIDE
        self.x = -self.side
        self.y = H // 2
        self.base_y = self.y
        self.speed_x = SQUARE_SPEED_X
        self.color = (255, 255, 255)
        self.score_value = SQUARE_SCORE
        self.t = 0

    def update(self):
        self.x += self.speed_x
        self.t += 0.05
        self.y = self.base_y + int(80 * math.sin(self.t))
        if self.x > W + self.side:
            self.x = -self.side
            self.base_y = random.randint(100, H - 100)

    def draw(self, surf):
        rect = pygame.Rect(self.x - self.side//2, self.y - self.side//2,
                           self.side, self.side)
        pygame.draw.rect(surf, self.color, rect)

    def collide(self, mx, my):
        return (abs(mx - self.x) < self.side//2 and
                abs(my - self.y) < self.side//2)


# создаём объекты 
balls = [Ball() for _ in range(BALL_N)]
square = Square()

# игровой цикл 
finished = False
while not finished:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            finished = True
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos
            # проверяем шарики
            for b in balls[:]:
                if b.collide(mx, my):
                    score += b.score_value
                    balls.remove(b)
                    balls.append(Ball())
            # проверяем квадрат
            if square.collide(mx, my):
                score += square.score_value
                square = Square()          # рождаем новый квадрат

    # обновляем
    for b in balls:
        b.update()
    square.update()

    # рисуем
    screen.fill(BLACK)
    for b in balls:
        b.draw(screen)
    square.draw(screen)

    txt = font.render(f'Score: {score}', True, WHITE)
    screen.blit(txt, (10, 10))
    pygame.display.flip()

pygame.quit()
sys.exit()