import pygame
import sys

pygame.init()

#Fenster erstellen
screen = pygame.display.set_mode((640,640))
#Name des Fensters
pygame.display.set_caption("GUERILLA")

x=0
y=0

stein = pygame.image.load("brick/brick1.png")

#Background als Bild einfügen
background = pygame.image.load("bg/bg10.png")
screen.blit(background, (0, 0))
with open("spielfeld1.txt","r") as f:       #Datei Spielfeld lesen als f und
    feld = f.readlines()                    #in der Variable 'feld' speichern. 'feld' ist deswegen eine Liste von aller Element der Datei
    #print(feld)


#Die Spielschleife(Das Zentrale Element des Spiels)
while True:

    #screen.fill((64,30,50))

    #Sachen auf das Spielfeld malen.
    # Wir betrachten ein Element der Liste Feld als 'zeile', was eine Menge von 1 und 0 ist
    for zeile in feld:
        # Durchlauf über das Element in 'zeile'
        for i in range (0,len(zeile)-1):
            pos= zeile[i]                 #'pos' repräsentiert ein Element in zeile entweder 1 oder 0
            #wir wollen eine Wand lassen für den 1 und die Straße für den 0, dann die länge x und die Breite y der Wand wird inkrementiert bis die dimension des Bildschirm.
            if pos == "1":
                screen.blit(stein, (x, y))
                x+= stein.get_width()
            else:
                x+= stein.get_width()
        x=0
        y+= stein.get_height()

    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
        #Game is over
             sys.exit()

def tutorial():
    global runtuto
    tuto_image= pygame.image.load("img.png")
    pos= pygame.mouse.get_pos()
    rect= pygame.draw.rect(screen, ('dark grey'), (650 ,750, 150, 90))
    show_text(objekt=screen, text='ok', size=30,position=(380, 300), color='white')
    while runtuto:
        screen.blit(tuto_image, (0,0))
        pygame.draw.rect(screen, ('dark grey'), (300, 200, 500, 500))
        show_text(objekt=screen, text='PLAYER 1:\n Up: W\nDown:S\nLeft: D, Right:A\nShoot:Space', size=50, position=(380, 300), color='white')  # text4
        pygame.draw.rect(screen, ('dark grey'), (800, 200, 500, 500))
        show_text(objekt=screen, text='PLAYER 2:\n Up: key up\nDown:Key down\nLeft: Key Left, Rigth:Key Rigth\nShoot:0_Pav_num', size=50,
                  position=(880, 300), color='white')  # text4
        pygame.display.update()

        if rect.collidepoint(pos):
            pygame.draw.rect(screen, ('blue'), (650 ,750, 150, 90))
            show_text(objekt=screen, text='ok', size=30, position=(380, 300), color='white')
            if pygame.mouse.get_pressed()[0] == 1:
                break
        pygame.display.update()
    runtuto = False
    menu()