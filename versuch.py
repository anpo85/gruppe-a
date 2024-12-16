import pygame
import sys

from pygame import mixer

pygame.init()

#Fenster erstellen
WIDTH=640
HEIGHT=640
screen = pygame.display.set_mode((WIDTH, HEIGHT))
#Name des Fensters
pygame.display.set_caption("GUERILLA")
stein = pygame.image.load("brick/brick1.png")
background = pygame.image.load("bg/bg10.png")
surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

#pygame.display.toggle_fullscreen()

mixer.music.load("sounds/battle-march-action-loop-6935.mp3")
mixer.music.play(-1)
#screen.blit(background, (0, 0))

#figur zeichnen
figur1= pygame.image.load("f1/dw1.png")


bewegt_recht = [pygame.image.load("f1/rg1.png"),pygame.image.load("f1/rg2.png"),pygame.image.load("f1/rg3.png"),pygame.image.load("f1/rg4.png"),pygame.image.load("f1/rg5.png"),pygame.image.load("f1/rg6.png"),pygame.image.load("f1/rg7.png"),pygame.image.load("f1/rg8.png")]
bewegt_links = [pygame.image.load("f1/lf1.png"), pygame.image.load("f1/lf2.png"),pygame.image.load("f1/lf3.png"),pygame.image.load("f1/lf4.png"), pygame.image.load("f1/lf5.png"),pygame.image.load("f1/lf6.png"), pygame.image.load("f1/lf7.png"), pygame.image.load("f1/lf8.png")]
bewegt_oben = [pygame.image.load("f1/up1.png"),pygame.image.load("f1/up2.png"),pygame.image.load("f1/up3.png"),pygame.image.load("f1/up4.png"),pygame.image.load("f1/up5.png"),pygame.image.load("f1/up6.png"),pygame.image.load("f1/up7.png"),pygame.image.load("f1/up8.png")]
bewegt_unten = [pygame.image.load("f1/dw1.png"),pygame.image.load("f1/dw2.png"),pygame.image.load("f1/dw6.png"),pygame.image.load("f1/dw4.png"),pygame.image.load("f1/dw6.png"),pygame.image.load("f1/dw5.png"),pygame.image.load("f1/dw7.png"),pygame.image.load("f1/dw8.png"),]

#screen.blit(figur1,(0,32))






felder = ["spielfeld1.txt", "spielfeld2.txt", "spielfeld3.txt"]

j=0
x=0
y=0
ab=0
ordo = 32
#(a,b)=(0,0)
vektor=set()
#screen.blit(figur1,(ab, ordo))
rect = pygame.draw.rect(screen, (0, 100, 100, 200), (100, 100, 50, 50))
wahl= "spielfeld1.txt"




# def menu():
#     global felder
#     #screen.fill((64,64,64))
#     if pygame.key.get_pressed()[pygame.K_1]:
#         return felder[0]
#
#     if pygame.key.get_pressed()[pygame.K_2]:
#         return felder[1]
#
#     if pygame.key.get_pressed()[pygame.K_3]:
#         return felder[2]
#     return None

def spieler_collision():
    spieler_rect =pygame.draw.rect(surface, (255, 255, 255, 128), (ab, ordo, 32, 32))
    return spieler_rect


def stein_collision(o,p):
    stein_rect = pygame.draw.rect(surface, (255, 255, 255, 128), (o, p, 32, 32))
    return stein_rect

def spielfigur():
    global ab, ordo,rect,vektor, unten,recht,links,oben
    unten,recht,links,oben = False,False,False,False

    screen.blit(figur1, (ab, ordo))

    for bewegt in range(0,8):
        #for (a,b) in vektor:

        if (pygame.key.get_pressed())[pygame.K_DOWN] :

            screen.blit(bewegt_unten[bewegt], (ab, ordo))
            unten = True

            ordo = min(HEIGHT,ordo+0.4)

        if (pygame.key.get_pressed())[pygame.K_RIGHT] and ab < 580:

            screen.blit(bewegt_recht[bewegt], (ab, ordo))
            recht = True
            ab += 0.4

        if (pygame.key.get_pressed())[pygame.K_LEFT] and ab >  28:
            screen.blit(bewegt_links[bewegt], (ab, ordo))
            links = True
            ab -= 0.4

        if (pygame.key.get_pressed())[pygame.K_UP] and ordo > 15:
            screen.blit(bewegt_oben[bewegt], (ab, ordo))
            ordo -= 0.4
            oben = True

# Die Kollisionen sind betrachtet abhängig von der verschiedenen Koordinate der Steine in der Variable vektor
        for (a,b) in vektor:
            if unten and stein_collision(a,b).colliderect(spieler_collision()):
                ordo = b - 32
            if recht and stein_collision(a, b).colliderect(spieler_collision()):
                ab = a - 32

            if links and stein_collision(a, b).colliderect(spieler_collision()):
                ab= a+32

            if stein_collision(a, b).colliderect(spieler_collision()):
                ordo= b+32

    pygame.display.flip()


def spielfeld():
    global x, y, vektor
    x, y = 0, 0
    screen.blit(background, (0, 0))

    with open(wahl, "r") as f:  # Datei Spielfeld lesen als f und
        feld = f.readlines()  # in der Variable 'feld' speichern. 'feld' ist deswegen eine Liste von aller Element der Datei
    # Sachen auf das Spielfeld malen.
    # Wir betrachten ein Element der Liste Feld als 'zeile', was eine Menge von 1 und 0 ist
    for zeile in feld:

        # Durchlauf über das Element in 'zeile'
        for i in range(0, len(zeile) - 1):
            pos = zeile[i]  # 'pos' repräsentiert ein Element in zeile entweder 1 oder 0
            # wir wollen eine Wand lassen für den 1 und die Straße für den 0, dann die länge x und die Breite y der Wand wird inkrementiert bis die dimension des Bildschirm.
            if pos == "1":
                vektor.add((x,y))
                screen.blit(stein, (x, y))

                x += stein.get_width()

            else:
                x += stein.get_width()
        x = 0
        y += stein.get_height()


    return vektor
        #pygame.display.update()





#Die Spielschleife(Das Zentrale Element des Spiels)
while True:

    spielfigur()
    spielfeld()

    # if menu() == None:
    #     menu()
    # else:
    #     spielfeld()
    #pygame.display.update()
    if pygame.key.get_pressed()[pygame.K_ESCAPE]:
        pygame.quit()
        sys.exit()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            # Game is over
            pygame.quit()
            sys.exit()