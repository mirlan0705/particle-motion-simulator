import pygame
import random

pygame.init()

screen = pygame.display.set_mode((800, 800))
pygame.display.set_caption("Particle Motion Simulator")

clock = pygame.time.Clock()

particles = []

for i in range(100):
    x = random.randint(0, 800)
    y = random.randint(0, 800)
    vx = random.randint(-3, 3)
    vy = random.randint(-3, 3)
    particles.append([x,y,vx,vy]) 

center_x = 400
center_y = 400

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.fill((0, 0, 0))

    for p in particles:
        dx = center_x - p[0]
        dy = center_y - p[1]

        distance = (dx**2 + dy**2) ** 0.5
        dx = dx / distance
        dy = dy / distance

        speed = 2
        p[0] = p[0] + dx * speed
        p[1] = p[1] + dy * speed

        if p[0] <= 0 or p[0] >= 800:
            p[2] = p[2] * -1
        
        if p[1] <= 0 or p[1] >= 800:
            p[3] = p[3] * -1
    
        pygame.draw.circle(screen, (255,255,255), (p[0],p[1]), 5)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()