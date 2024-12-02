from random import choice

import pygame
import sys

pygame.init()

#Fenster erstellen
screen = pygame.display.set_mode((640,640))
#Name des Fensters
pygame.display.set_caption("GUERILLA")

x=0
y=0
#spielfled Material
stein = pygame.image.load("brick/bric20.png")
bg =pygame.image.load("bg/bg10.png")

#figur Material
fig_recht = [pygame.image.load("f1/rg1.png"),pygame.image.load("f1/rg2.png"),pygame.image.load("f1/rg3.png"),pygame.image.load("f1/rg4.png"),pygame.image.load("f1/rg5.png"),
             pygame.image.load("f1/rg6.png"),pygame.image.load("f1/rg7.png"),pygame.image.load("f1/rg8.png")]
fig_links = [pygame.image.load("f1/lf1.png"),pygame.image.load("f1/lf2.png"),pygame.image.load("f1/lf3.png"), pygame.image.load("f1/lf4.png"),
             pygame.image.load("f1/lf5.png"), pygame.image.load("f1/lf6.png"),pygame.image.load("f1/lf7.png"), pygame.image.load("f1/lf8.png")]
fig_oben = [pygame.image.load("f1/up1.png"),pygame.image.load("f1/up2.png"),pygame.image.load("f1/up3.png"), pygame.image.load("f1/up4.png"), pygame.image.load("f1/up5.png"), pygame.image.load("f1/up6.png"), pygame.image.load("f1/up7.png"), pygame.image.load("f1/up8.png") ]
fig_unter = [pygame.image.load("f1/dw1.png"),pygame.image.load("f1/dw2.png"), ]
fig_dow = pygame.image.load("f1/dw1.png")

#Stelle der Figure
x_fig=320
y_fig=320
speed =1
def spieler():
    global x_fig,y_fig
    screen.blit(fig_dow, (x_fig, y_fig))
    keys = pygame.key.get_pressed()
    for move in range (4):
        if keys[pygame.K_UP]:
            screen.blit(fig_oben[move // 4], (x_fig, y_fig))
            y_fig = max(0, y_fig - speed)
            print('haut')
        if keys[pygame.K_DOWN]:
            screen.blit(fig_unter[move // 4], (x_fig, y_fig))
            y_fig = min(608, y_fig + speed)
            print('bas')
        if keys[pygame.K_LEFT]:
            screen.blit(fig_links[move // 4], (x_fig, y_fig))
            x_fig = max(0, x_fig - speed)
            print('gauche')
        if keys[pygame.K_RIGHT]:
            screen.blit(fig_recht[move // 4], (x_fig, y_fig))
            print('droite')
            x_fig = min(608, x_fig + speed)


    pygame.display.update()


#Spielfeld Datei offnen
spielfelder = ["spielfeld1.txt","spielfeld2.txt","spielfeld3.txt"]
def menu():

    keys = pygame.key.get_pressed()
    if keys[pygame.K_1]:
        choix = 0
        return choix
    if keys[pygame.K_2]:
        choix = 1
        return choix
    if keys[pygame.K_3]:
        choix = 2
        return choix
    return None




def colision():
    global x_col, y_col, colision
    x_col, y_col = 0, 0
    colision = []

    with open(spielfelder[0], "r") as f:  # Datei Spielfeld lesen als f und
        feld = f.readlines()  # in der Variable 'feld' speichern. 'feld' ist deswegen eine Liste von aller Element der Datei
        # print(feld)'''
    # Sachen auf das Spielfeld malen.
    # Wir betrachten ein Element der Liste Feld als 'zeile', was eine Menge von 1 und 0 ist
    for zeile in feld:
        # Durchlauf über das Element in 'zeile'
        for i in range(0, len(zeile) - 1):
            pos = zeile[i]  # 'pos' repräsentiert ein Element in zeile entweder 1 oder 0
            # wir wollen eine Wand lassen für den 1 und die Straße für den 0, dann die länge x und die Breite y der Wand wird inkrementiert bis die dimension des Bildschirm.
            if pos == "1":
                for j in range(0, fig_dow.get_width()):
                    x_col =i
                    colision.append((x_col, y_col))
    y_col +=1
    return colision



def draw_spielfeld():
    global  x,y
    with open(spielfelder[0], "r") as f:  # Datei Spielfeld lesen als f und
        feld = f.readlines()  # in der Variable 'feld' speichern. 'feld' ist deswegen eine Liste von aller Element der Datei
    # Sachen auf das Spielfeld malen.
    # Wir betrachten ein Element der Liste Feld als 'zeile', was eine Menge von 1 und 0 ist
    for zeile in feld:
        # Durchlauf über das Element in 'zeile'
        for i in range(0, len(zeile) - 1):
            pos = zeile[i]  # 'pos' repräsentiert ein Element in zeile entweder 1 oder 0
            # wir wollen eine Wand lassen für den 1 und die Straße für den 0, dann die länge x und die Breite y der Wand wird inkrementiert bis die dimension des Bildschirm.
            if pos == "1":
                bg.blit(stein, (x, y))
                x += stein.get_width()

            else:
                x += stein.get_width()
        x = 0
        y += stein.get_height()
    screen.blit(bg, (0, 0))

    pygame.display.update()



#Die Spielschleife(Das Zentrale Element des Spiels)
while True:

    draw_spielfeld()
    spieler()


    pygame.time.Clock().tick(40)
    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
        #Game is over
             sys.exit()