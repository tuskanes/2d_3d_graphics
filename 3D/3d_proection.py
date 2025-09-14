import pygame

from m4 import *

width, height = 800, 600

pygame.display.set_caption('3D Pyramid')
screen = pygame.display.set_mode((width, height))
clock = pygame.time.Clock()
scale = 100
circle_pos = np.array([width /2 , height / 2])

vertices = np.array([
    [0, 0, 1],    # вершина
    [-1, -1, -1],
    [1, -1, -1],
    [0, 1, -1]
])

indeces = np.array([
    [0, 1],  # вершина і основа
    [0, 2],
    [0, 3],
    [1, 2],  # основа ребра
    [2, 3],
    [3, 1]
])

colors = [(93, 138, 168),
          (164, 198, 57),
          (0, 127, 255),
          (0, 0, 0),
          (102, 255, 0),
          (255,255,255)]

pyramid = M4(vertices)

while True:
    clock.tick(60)
    keys = pygame.key.get_pressed()
    screen.fill((255, 255, 255))
    current_color = colors[(pygame.time.get_ticks() // 2000) % len(colors)]

    rotation_speed = 0.05  # кут за кадр у радіанах
    if keys[pygame.K_w]:
        pyramid.x_rotate(rotation_speed)
    elif keys[pygame.K_s]:
        pyramid.x_rotate(-rotation_speed)
    elif keys[pygame.K_a]:
        pyramid.y_rotate(rotation_speed)
    elif keys[pygame.K_d]:
        pyramid.y_rotate(-rotation_speed)


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                exit()

    # Операції, що будуть завжди
    pyramid.z_rotate(rotation_speed / 2)

    pyramid.projection()

    for point in pyramid.projected:
        x = (point[0] * 100) + circle_pos[0]
        y = point[1] * 100 + circle_pos[1]
        pygame.draw.circle(screen, (255,0,0), (x,y), 5)

    for ind in indeces:
        x1 = pyramid.projected[ind[0], 0] * scale + circle_pos[0]
        y1 = pyramid.projected[ind[0], 1] * scale + circle_pos[1]
        x2 = pyramid.projected[ind[1], 0] * scale + circle_pos[0]
        y2 = pyramid.projected[ind[1], 1] * scale + circle_pos[1]

        pygame.draw.line(screen, current_color, (x1, y1), (x2, y2), 2)

    pygame.display.update()