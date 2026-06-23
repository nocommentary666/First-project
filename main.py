import pygame, sys
#general setup
pygame.init()
clock = pygame.time.Clock()

#setup the main window
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Pong')
# create objects

while True:
    #handling input
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    #updating window
    pygame.display.flip()
    clock.tick(60)

