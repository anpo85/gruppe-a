import pygame
import sys

from pygame.examples.video import backgrounds

pygame.init()

#Fenster erstellen
screen = pygame.display.set_mode((640,640))
#Name des Fensters
pygame.display.set_caption("GUERILLA")

stein = pygame.image.load("brick/brick1.png")
background = pygame.image.load("bg/bg10.png")
screen.blit(background,(640,640))




with open("spielfeld1.txt","r") as f:       #Datei Spielfeld lesen als f und
    feld = f.readlines()                    #in der Variable 'feld' speichern. 'feld' ist deswegen eine Liste von aller Element der Datei
         #print(feld)


x=0
y=0
def spielfeld():
    global x,y
    # Sachen auf das Spielfeld malen.
    # Wir betrachten ein Element der Liste Feld als 'zeile', was eine Menge von 1 und 0 ist
    for zeile in feld:
        # Durchlauf über das Element in 'zeile'
        for i in range(0, len(zeile) - 1):
            pos = zeile[i]  # 'pos' repräsentiert ein Element in zeile entweder 1 oder 0
            # wir wollen eine Wand lassen für den 1 und die Straße für den 0, dann die länge x und die Breite y der Wand wird inkrementiert bis die dimension des Bildschirm.
            if pos == "1":
                screen.blit(stein, (x, y))
                x += stein.get_width()
            else:
                x += stein.get_width()
        x = 0
        y += stein.get_height()




#Die Spielschleife(Das Zentrale Element des Spiels)
while True:

    #screen.fill((64,30,50))
    spielfeld()
    # felder = ["spielfeld1.txt", "spielfeld2.txt", "spielfeld3.txt"]
    # if pygame.key.get_pressed()[pygame.K_1]:
    #     wahl = felder[0]
    #     print(wahl)
    # if pygame.key.get_pressed()[pygame.K_2]:
    #     wahl = felder[1]
    # if pygame.key.get_pressed()[pygame.K_3]:
    #     wahl = felder[2]

    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
        #Game is over
             sys.exit()