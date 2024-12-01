import pygame
import sys

pygame.init()

#Fenster erstellen
screen = pygame.display.set_mode((640,640))
#Name des Fensters
pygame.display.set_caption("GUERILLA")
wahl = 0
felder = ["spielfeld1.txt", "spielfeld2.txt", "spielfeld3.txt"]
if pygame.key.get_pressed()[pygame.K_1]:
    wahl= felder[0]
if pygame.key.get_pressed()[pygame.K_2]:
    wahl = felder[1]
if pygame.key.get_pressed()[pygame.K_3]:
    wahl = felder[2]


x=0
y=0
def spielfeld():
    
stein = pygame.image.load("brick/brick1.png")

with open(wahl,"r") as f:       #Datei Spielfeld lesen als f und
    feld = f.readlines()                    #in der Variable 'feld' speichern. 'feld' ist deswegen eine Liste von aller Element der Datei
    print(feld)


#Die Spielschleife(Das Zentrale Element des Spiels)
while True:

    #screen.fill((64,30,50))

    # Sachen auf das Spielfeld malen.
    # Wir betrachten ein Element der Liste Feld als 'zeile', was eine Menge von 1 und 0 ist


    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
        #Game is over
             sys.exit()