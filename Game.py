import pygame
import sys

pygame.init()

screen = pygame.display.set_mode((640,640))
x=0
y=0
#bric = pygame.

with open("spielfeld1.txt","r") as f:
    feld = f.readlines()
    print(feld)
while True:

    screen.fill((64,30,50))
    for zeile in feld:
        for i in zeile:
            pos= zeile[i]
            if pos == "1":
                screen.blit(screen, (0, 0))

    pygame.display.flip()









    for event in pygame.event.get():
        if event.type == pygame.QUIT:
        #Game is over
             sys.exit()