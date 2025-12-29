# Source - https://stackoverflow.com/a
# Posted by Rabbid76, modified by community. See post 'Timeline' for change history
# Retrieved 2025-12-25, License - CC BY-SA 4.0

import pygame, sys

clock = pygame.time.Clock()
wn_size = (800, 600)
pygame.init()

screen = pygame.display.set_mode(wn_size)

bg_change = False

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bg_change = not bg_change

    if bg_change == True:
        screen.fill((255,255,255))
    else:
        screen.fill((0, 0, 0))

    pygame.display.update()
    clock.tick(60)

