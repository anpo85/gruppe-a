

import pygame
import sys



pygame.init()

#Fenster erstellen
screen = pygame.display.set_mode((640,640))
#Name des Fensters
pygame.display.set_caption("GUERILLA")
stein = pygame.image.load("brick/brick1.png")
background = pygame.image.load("bg/bg10.png")


#figur zeichnen
figur1= pygame.image.load("f1/rg1.png")
bewegt_recht = pygame.image.load("f1/rg1.png")#[pygame.image.load("f1/rg.png"),pygame.image.load("f1/rg1.png"),pygame.image.load("f1/rg2.png"),pygame.image.load("f1/rg3.png"),pygame.image.load("f1/rg4.png"),pygame.image.load("f1/rg5.png"),pygame.image.load("f1/rg6.png"),pygame.image.load("f1/rg7.png"),pygame.image.load("f1/rg8.png")]
bewegt_links = pygame.image.load("f1/lf1.png")#[pygame.image.load("f1/lf.png"),pygame.image.load("f1/lf1.png"), pygame.image.load("f1/lf2.png"),pygame.image.load("f1/lf3.png"),pygame.image.load("f1/lf4.png"), pygame.image.load("f1/lf5.png"),pygame.image.load("f1/lf6.png"), pygame.image.load("f1/lf7.png"), pygame.image.load("f1/lf8.png")]
bewegt_oben = pygame.image.load("f1/up1.png")#[pygame.image.load("f1/up.png"),pygame.image.load("f1/up1.png"),pygame.image.load("f1/up2.png"),pygame.image.load("f1/up3.png"),pygame.image.load("f1/up4.png"),pygame.image.load("f1/up5.png"),pygame.image.load("f1/up6.png"),pygame.image.load("f1/up7.png"),pygame.image.load("f1/up8.png")]
bewegt_unten = pygame.image.load("f1/dw1.png")#[pygame.image.load("f1/dw.png"),pygame.image.load("f1/dw1.png"),pygame.image.load("f1/dw2.png"),pygame.image.load("f1/dw3.png"),pygame.image.load("f1/dw4.png"),pygame.image.load("f1/dw5.png"),pygame.image.load("f1/dw6.png"),pygame.image.load("f1/dw7.png"),pygame.image.load("f1/dw8.png"),]

#screen.blit(figur1,(0, 32))

j=0

felder = ["spielfeld1.txt", "spielfeld2.txt", "spielfeld3.txt"]
print(felder[0])
x=0
y=0
ab=0
ordo = 32
vector = []

wahl= "spielfeld1.txt"

def menu():
    global felder
    #screen.fill((64,64,64))
    if pygame.key.get_pressed()[pygame.K_1]:
        return felder[0]

    if pygame.key.get_pressed()[pygame.K_2]:
        return felder[1]

    if pygame.key.get_pressed()[pygame.K_3]:
        return felder[2]
    return None


def spielfigur():

    global ab,ordo
    #+screen.blit(background, (0, 0))
    screen.blit(figur1, (ab, ordo))

    if (pygame.key.get_pressed())[pygame.K_DOWN] and ordo< 580:

        screen.blit(bewegt_unten, (ab, ordo))
        ordo+=0.3
        #pygame.display.update()
    if (pygame.key.get_pressed())[pygame.K_RIGHT] and ab<580:

        screen.blit(bewegt_recht, (ab, ordo))
        ab+=0.3
        #pygame.display.update()
    if (pygame.key.get_pressed())[pygame.K_LEFT] and ab>32:

        screen.blit(bewegt_links, (ab, ordo))
        ab-=0.3
        #pygame.display.update()
    if (pygame.key.get_pressed())[pygame.K_UP] and ordo>32:

        screen.blit(bewegt_oben, (ab, ordo))
        ordo-=0.3
        #pygame.display.update()


     #for (a,b) in vector:
         
    pygame.display.update()








def spielfeld():
    global x,y#, vector
    x,y=0,0
    screen.blit(background, (0, 0))
    #screen.blit(figur1, (ab, ordo))
    with open(wahl, "r") as f:  # Datei Spielfeld lesen als f und
        feld = f.readlines()  # in der Variable 'feld' speichern. 'feld' ist deswegen eine Liste von aller Element der Datei
        # print(feld)

    # Sachen auf das Spielfeld malen.
    # Wir betrachten ein Element der Liste Feld als 'zeile', was eine Menge von 1 und 0 ist
    for zeile in feld:
        # Durchlauf über das Element in 'zeile'
        for i in range(0, len(zeile) - 1):
            pos = zeile[i]  # 'pos' repräsentiert ein Element in zeile entweder 1 oder 0
            # wir wollen eine Wand lassen für den 1 und die Straße für den 0, dann die länge x und die Breite y der Wand wird inkrementiert bis die dimension des Bildschirm.
            if pos == "1":
                #vector.append((x,y))
                screen.blit(stein, (x, y))
                x += stein.get_width()
            else:
                x += stein.get_width()

            #print(vector)
        x = 0
        y += stein.get_height()


        #pygame.display.update()

    #return vector




#Die Spielschleife(Das Zentrale Element des Spiels)
while True:



    spielfigur()
    spielfeld()
    # if menu() == None:
    #     menu()
    # else:
    #      spielfeld()
    # if spielfeld() :
    #         spielfigur()


    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            # Game is over
            sys.exit()

