import pygame
import sys

from pygame import mixer

pygame.init()

#Fenster erstellen
WIDTH=1500
HEIGHT=800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
#Name des Fensters
pygame.display.set_caption("GUERILLA")
stein = pygame.image.load("brick/brick1.png")
background = pygame.image.load("bg/bg.png")
surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

#pygame.display.toggle_fullscreen()
songs=["sounds/battle-march-action-loop-6935.mp3","sounds/dramatic-reveal-21469.mp3","sounds/select-sound-thing-100628.mp3","sounds/epic-hybrid-logo-157092.mp3","sounds/cute-level-up-3-189853.mp3"]
def play_song(index,dauer):
    mixer.music.load(songs[index])
    mixer.music.play(dauer)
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
#rect = pygame.draw.rect(screen, (0, 100, 100, 200), (100, 100, 50, 50))
wahl= "file.txt"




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

    global ab, ordo,vektor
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


def spielfeld(W):
    global x, y, vektor
    x, y = 0, 0
    screen.blit(background, (0, 0))

    with open(W, "r") as f:  # Datei Spielfeld lesen als f und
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

# rect = pygame.Rect(0,400,110,60)
# rect2 = pygame.Rect(0,470,110,60)
# black = (0, 0, 0)
# font = pygame.font.Font(None, 18)  # None verwendet die Standard-Schriftart, 36 ist die Schriftgröße
#text = font.render('Hallo, Pygame!', True, black)

runMenu=True
runGame= False
menu_background= pygame.image.load("menu/menu.jpg")
font_path="police/Hakime Script.ttf"
font_path2 = "police/Happy Summer.ttf"
font1 = pygame.font.Font(font_path2, 100)

Wahl=""

def menu():
    global  Wahl,runMenu,runGame
    titel = font1.render('GUERILLA', True, 'dark blue')
    pos = pygame.mouse.get_pos()
    keys = pygame.mouse.get_pressed()
    choose=[]
    color = [(0, 250, 0), (100, 173, 0), (60, 20, 200)]
    rectangle = [pygame.Rect(0, 400, 130, 60), pygame.Rect(0, 470, 130, 60), pygame.Rect(0, 540, 130, 60)]
    texte = ["Spielfeld1","Spielfeld2", "Spielfeld3"]
    screen.fill((250, 250, 250))
    font = pygame.font.Font(font_path, 18)
    screen.blit(menu_background,(0,0))
    for k in range(0, 3):

        rect=pygame.draw.rect( screen, color[k], rectangle[k])
        text = font.render(texte[k], True, (0,0,0))
        text_rect3 = text.get_rect(center=rectangle[k].center)
        screen.blit(text, text_rect3)
        screen.blit(titel, (600, 0))

        choose.append(rect)


    if choose[0].collidepoint(pos):
        Wahl=felder[0]
        if keys[0]==1:
             play_song(4, 1)
             pygame.time.delay(500)
             runMenu = False
             runGame =True
    if choose[1].collidepoint(pos):
        Wahl = felder[1]
        if keys[0] == 1:
            play_song(3, 1)
            pygame.time.delay(600)
            runMenu = False
            runGame = True
    if choose[2].collidepoint(pos):
        Wahl = felder[2]
        if keys[0] == 1:
            play_song(3, 1)
            pygame.time.delay(600)
            runMenu = False
            runGame = True

    pygame.display.flip()

play_song(1, -1)
while runMenu:

      menu()

      pygame.display.flip()

      for event in pygame.event.get():
          if event.type == pygame.QUIT:
              # Game is over
              pygame.quit()
              sys.exit()

    # window.fill((250,250,250))
    # pygame.draw.rect(window,(0,250,0),rect)
    # pygame.draw.rect(window, (0,250,0), rect2)
    # text_rect = text.get_rect(center=rect.center)
    # text_rect2 = text.get_rect(center=rect2.center)
    # window.blit(text, text_rect)  # Text auf das Rechteck zeichnen
    # window.blit(text, text_rect2)
    # pygame.display.flip()



play_song(0, -1)
while runGame:

    spielfigur()
    spielfeld(Wahl)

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