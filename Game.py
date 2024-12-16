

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
bewegt_recht = pygame.image.load("f1/rg1.png")
bewegt_links = pygame.image.load("f1/lf1.png")
bewegt_oben = pygame.image.load("f1/up1.png")
bewegt_unten = pygame.image.load("f1/dw1.png")
#screen.blit(figur1,(0, 32))

j=0

felder = ["spielfeld1.txt", "spielfeld2.txt", "spielfeld3.txt"]
print(felder[0])
x=0
y=0
ab=0
ordo = 32
k = 0
p = 1
vector = set()
arr=[[]]
down = True
n, m = 0, 0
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

    global ab,ordo,down,arr,n,m


    screen.blit(figur1, (ab, ordo))
    #pygame.time.delay(100)
    #print(vector)
    if (pygame.key.get_pressed())[pygame.K_DOWN] and ordo< 575:
        screen.blit(bewegt_unten, (ab, ordo))
        ordo += 0.5
        down =True
    if (pygame.key.get_pressed())[pygame.K_RIGHT] and ab<580:

        screen.blit(bewegt_recht, (ab, ordo))
        ab+=0.5
        #pygame.display.update()
    if (pygame.key.get_pressed())[pygame.K_LEFT] and ab>32:

        screen.blit(bewegt_links, (ab, ordo))
        ab-=0.5
        #pygame.display.update()
    if (pygame.key.get_pressed())[pygame.K_UP] and ordo>32:

        screen.blit(bewegt_oben, (ab, ordo))
        ordo-=0.3
        #pygame.display.update()

    else:
        screen.blit(bewegt_unten, (ab, ordo))
        
        # for (a,b) in vector:
        #     if down and (a,b)==(ab,ordo):
     #         ordo=a+32
    # for n,m in range len(arr):
    #     print(n)
    #     if down and n != 1:
    #        ordo+=1
    #     elif down and n == 1:
    #         ordo+=32
    pygame.display.update()
     #for (a,b) in vector:
         









def spielfeld():
    global x,y, vector,arr
    x,y=0,0
    #arr=[]
    screen.blit(background, (0, 0))
    #screen.blit(figur1, (ab, ordo))
    with open(wahl, "r") as f:  # Datei Spielfeld lesen als f und
        feld = f.readlines()  # in der Variable 'feld' speichern. 'feld' ist deswegen eine Liste von aller Element der Datei
        # print(feld)

    # Sachen auf das Spielfeld malen.
    # Wir betrachten ein Element der Liste Feld als 'zeile', was eine Menge von 1 und 0 ist
    j = 0
    arr = [[0 for _ in range(20)] for _ in range(20)]
    for zeile in feld:
        # Durchlauf über das Element in 'zeile'
        for i in range(0, len(zeile) - 1):
            pos = zeile[i]  # 'pos' repräsentiert ein Element in zeile entweder 1 oder 0
            # wir wollen eine Wand lassen für den 1 und die Straße für den 0, dann die länge x und die Breite y der Wand wird inkrementiert bis die dimension des Bildschirm.
            if pos == "1":
                arr[j][i] = 1
                vector.add((x,y))
                screen.blit(stein, (x, y))
                x += stein.get_width()
            else:
                x += stein.get_width()
        j+=1
        #print(vector)
        x = 0
        y += stein.get_height()

        #pygame.display.update()

    return vector , arr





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


    #pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            # Game is over
            sys.exit()