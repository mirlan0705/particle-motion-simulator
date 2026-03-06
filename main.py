import pygame
import random

pygame.init()

screen = pygame.display.set_mode((800, 800))
pygame.display.set_caption("Particle Motion Simulator")

clock = pygame.time.Clock()

x = 100
y = 100
vx = 5
vy = 2.5

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    x = x + vx
    y = y + vy

    if x <= 0 or x >= 800:
        vx *= -1

    if y <= 0 or y >= 800:
        vy *= -1
    
    screen.fill((0, 0, 0))
    pygame.draw.circle(screen, (255,255,255), (x,y), 5)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()