import pygame

pygame.init()

#Fenster
RESOLUTION = (1024, 768)
screen = pygame.display.set_mode(RESOLUTION )

#Player


#Game loop
while True:

    #Event handler
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            exit()

    #Rendern
    screen.fill((255, 255, 255))
    pygame.display.flip()