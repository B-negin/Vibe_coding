import pygame, random, sys

pygame.init()
WIDTH, HEIGHT = 600, 400
CELL = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# رنگ‌ها
GREEN = (0,200,0); RED = (200,0,0); BLACK = (0,0,0)

snake = [(WIDTH//2, HEIGHT//2)]
direction = (CELL, 0)
food = (random.randrange(0, WIDTH, CELL), random.randrange(0, HEIGHT, CELL))

def draw():
    screen.fill(BLACK)
    for x,y in snake:
        pygame.draw.rect(screen, GREEN, (x,y,CELL,CELL))
    pygame.draw.rect(screen, RED, (*food,CELL,CELL))
    pygame.display.flip()

while True:
    for e in pygame.event.get():
        if e.type==pygame.QUIT: sys.exit()
        elif e.type==pygame.KEYDOWN:
            if e.key==pygame.K_UP and direction!=(0,CELL): direction=(0,-CELL)
            if e.key==pygame.K_DOWN and direction!=(0,-CELL): direction=(0,CELL)
            if e.key==pygame.K_LEFT and direction!=(CELL,0): direction=(-CELL,0)
            if e.key==pygame.K_RIGHT and direction!=(-CELL,0): direction=(CELL,0)

    # حرکت
    new = (snake[0][0]+direction[0], snake[0][1]+direction[1])
    if (new in snake or not 0<=new[0]<WIDTH or not 0<=new[1]<HEIGHT): sys.exit()
    snake.insert(0,new)

    # غذا
    if new==food:
        food = (random.randrange(0, WIDTH, CELL), random.randrange(0, HEIGHT, CELL))
    else:
        snake.pop()

    draw()
    clock.tick(10)
