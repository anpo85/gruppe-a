import pygame
import sys

pygame.init()

screen = pygame.display.set_mode((700,640))
x=0
y=0
bric = pygame.image.load("bric/bric1.png")

with open("spielfeld1.txt","r") as f:
    feld = f.readlines()
    print(feld)
while True:

    #screen.fill((64,30,50))
    for zeile in feld:
        for i in range (0,len(zeile)):
            pos= zeile[i]
            print(pos)
            if pos == "1":
                screen.blit(bric, (x, y))
                x+= bric.get_height()
            elif pos != "1":
                x=x+0
        x=0
        y+= bric.get_height()


    pygame.display.update()









    for event in pygame.event.get():
        if event.type == pygame.QUIT:
        #Game is over
             sys.exit()