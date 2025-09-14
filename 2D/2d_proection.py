import pygame

from m3 import *

width, height = 800, 600

pygame.display.set_caption('2D Square')
screen = pygame.display.set_mode((width, height))
clock = pygame.time.Clock()
scale = 100
circle_pos = np.array([width /2 , height / 2])

vertices = np.array([
    [-1,1],
    [1,1],
    [1,-1],
    [-1,-1],
])

indeces = np.array([
    [0,1],
    [1,2],
    [2,3],
    [3,0]
])

square = M3(vertices)
x = 0
speed = 0.1
scaling = 1.01

trajectory = []
while True:
    clock.tick(60)
    keys = pygame.key.get_pressed()
    screen.fill((255, 255, 255))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                exit()


    square.scale(scaling,1)
    square.translate(speed,0)
    square.scale(1,scaling)


    x += speed
    if x  > width:
        speed = - abs(speed)
        scaling = 0.99
    elif  x  < 0:
        speed = abs(speed)
        scaling = 1.01

    for point in square.vertices:
        x = (point[0] * scale) + circle_pos[0]
        y = point[1] * scale + circle_pos[1]
        pygame.draw.circle(screen, (255,0,0), (x,y), 5)

    for ind in indeces:
        x1 = square.vertices[ind[0], 0] * scale + circle_pos[0]
        y1 = square.vertices[ind[0], 1] * scale + circle_pos[1]
        x2 = square.vertices[ind[1], 0] * scale + circle_pos[0]
        y2 = square.vertices[ind[1], 1] * scale + circle_pos[1]

        pygame.draw.line(screen, (0,0,0), (x1, y1), (x2, y2), 2)

    cx = np.mean(square.vertices[:, 0]) * scale + circle_pos[0]
    cy = np.mean(square.vertices[:, 1]) * scale + circle_pos[1]
    trajectory.append((cx, cy))

    for point in trajectory:
        pygame.draw.circle(screen, (0, 0, 255), (point[0], point[1]), 2)

    pygame.display.update()