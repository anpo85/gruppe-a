

import pygame
import sys


pygame.init()

# Fenster erstellen
width = 640
height = 640
screen = pygame.display.set_mode((width, height))
# Name des Fensters
pygame.display.set_caption("GUERILLA")
# Transparency managment variable
surface = pygame.Surface((width,height), pygame.SRCALPHA)# managr the transparency of all the collision rectangle


x = 0
y = 0
# ------spielfled Material----
stein = pygame.image.load("brick/bric20.png")
bg = pygame.image.load("bg/bg10.png")

# -------------Player Materials----------
# Move Images
fig_recht = [pygame.image.load("f1/rg1.png"), pygame.image.load("f1/rg2.png"), pygame.image.load("f1/rg3.png"),
             pygame.image.load("f1/rg4.png"), pygame.image.load("f1/rg5.png"),
             pygame.image.load("f1/rg6.png"), pygame.image.load("f1/rg7.png"), pygame.image.load("f1/rg8.png")]
fig_links = [pygame.image.load("f1/lf1.png"), pygame.image.load("f1/lf2.png"), pygame.image.load("f1/lf3.png"),
             pygame.image.load("f1/lf4.png"),
             pygame.image.load("f1/lf5.png"), pygame.image.load("f1/lf6.png"), pygame.image.load("f1/lf7.png"),
             pygame.image.load("f1/lf8.png")]
fig_oben = [pygame.image.load("f1/up1.png"), pygame.image.load("f1/up2.png"), pygame.image.load("f1/up3.png"),
            pygame.image.load("f1/up4.png"), pygame.image.load("f1/up5.png"), pygame.image.load("f1/up6.png"),
            pygame.image.load("f1/up7.png"), pygame.image.load("f1/up8.png")]
fig_unter = [pygame.image.load("f1/dw1.png"), pygame.image.load("f1/dw2.png"), pygame.image.load("f1/dw3.png"),
             pygame.image.load("f1/dw4.png"), pygame.image.load("f1/dw5.png"), pygame.image.load("f1/dw6.png"),
             pygame.image.load("f1/dw7.png"), pygame.image.load("f1/dw8.png"), ]
fig_dow = pygame.image.load("f1/dw1.png")

# Stelle der Figure
x_fig = 320
y_fig = 320
speed = 2
fps = 64  # frame per second

# collision foonctions
coord = set()  # set of all the positions of Brics
'''def colision(rect1,rect2,a,b):
    if rect1.colliderect(rect2):
        return pygame.draw.rect(screen, ('red'),(a-1, b-1, 34, 34))'''


# colision rectangles
def wall_rect(a1, b1):
    'create rectangle around the wall'

    retstein_col = pygame.draw.rect(surface, (0,0,0, 0),
                                    (a1 - 1, b1 - 1, 34, 34))  # Colison rectangle for the wall
    return retstein_col


def player_rect():
    'create rectangle around the player'
    fig_rect_col = pygame.draw.rect(surface, (0, 0, 0, 0), (x_fig, y_fig, 32, 32))  # Coliisonrectangle for the player
    return fig_rect_col


# creation of bullet
def bullet(direct_x, direct_y):
    'this function manage the bullet'
    speed2 = 5
    xb = x_fig + 16
    yb = y_fig + 16
    lifetime = 15

    for i in range(lifetime):
        pygame.draw.circle(screen, (255, 255, 255), (xb, yb), 2)
        xb += direct_x * i*speed2
        yb += direct_y * i*speed2
        pygame.display.update()


def call_bullet():
    global up, down, left, right
    'this function call a bullet'
    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
        if up == True and down == False and left == False and right == False:
          # the bullet move downward
            bullet(0, -1)

        elif up == False and down == True and left == False and right == False:
            # the bullet move upward
            bullet(0, 1)
        elif up == False and down == False and left == True and right == False:
            # the bullet move downward
            bullet(-1, 0)
        elif up == False and down == False and left == False and right == True:
            # the bullet move downward
            bullet(1, 0)
        else:
            # the bullet move upward
            bullet(0, 1)






def spieler():
    global x_fig, y_fig, left, right, up, down, speed, coord

    # direction test
    left = False
    right = False
    up = False
    down = False

    keys = pygame.key.get_pressed()
    for move in range(0, 8):

        # ------keys of move----

        if keys[pygame.K_UP]:
            screen.blit(fig_oben[move // 2], (x_fig, y_fig))
            y_fig = max(0, y_fig - speed)
            up = True
            down = False
            left = False
            right = False
            call_bullet()

            print('haut', up)


        elif keys[pygame.K_DOWN]:
            screen.blit(fig_unter[move // 2], (x_fig, y_fig))
            y_fig = min(608, y_fig + speed)
            down = True
            up = False
            left = False
            right = False
            call_bullet()

            print('bas')

        elif keys[pygame.K_LEFT]:
            screen.blit(fig_links[move // 2], (x_fig, y_fig))
            x_fig = max(0, x_fig - speed)
            left = True
            right = False
            up = False
            down = False
            call_bullet()

            print('gauche')

        elif keys[pygame.K_RIGHT]:
            screen.blit(fig_recht[move // 2], (x_fig, y_fig))
            x_fig = min(608, x_fig + speed)
            right = True
            up = False
            down = False
            left = False
            call_bullet()

            print('droite')


        else:
            screen.blit(fig_dow, (x_fig, y_fig))
            if keys[pygame.K_SPACE]: call_bullet() #draw bullet


        # ---------verification of collision
        for (a, b) in coord:
            # wall_rect(a, b)
            if up and wall_rect(a, b).colliderect(player_rect()):
                'Top colision '
                # colision(wall_rect(a, b), player_rect(), x_fig, y_fig)

                y_fig = b + 35


            elif down and wall_rect(a, b).colliderect(player_rect()):
                'Bottom Collision'
                # colision(wall_rect(a, b), player_rect(), x_fig, y_fig)
                y_fig = min(b - 33, y_fig)
            elif left and wall_rect(a, b).colliderect(player_rect()):
                'Left Collision'
                # colision(wall_rect(a, b), player_rect(), x_fig, y_fig)
                x_fig = max(a + 33, x_fig)
            elif right and wall_rect(a, b).colliderect(player_rect()):
                'Left Collision'
                # colision(wall_rect(a, b), player_rect(), x_fig, y_fig)
                x_fig = min(a - 33, x_fig)

    # pygame.time.Clock().tick(16)
    pygame.display.update()


# Spielfeld Datei offnen
spielfelder = ["spielfeld1.txt", "spielfeld2.txt", "spielfeld3.txt"]


def menu():
    'this function manage the menu'


    '''if keys[pygame.K_1]:
        choix = 0
        return choix
    if keys[pygame.K_2]:
        choix = 1
        return choix
    if keys[pygame.K_3]:
        choix = 2
        return choix
    return None'''


def draw_spielfeld(f):
    'Draw the Game field in function of the Binary-text file'
    global x, y, stein_rect_col, coord
    x, y = 0, 0
    screen.blit(bg, (0, 0))
    with open(spielfelder[f], "r") as f:  # Datei Spielfeld lesen als f und
        feld = f.readlines()  # in der Variable 'feld' speichern. 'feld' ist deswegen eine Liste von aller Element der Datei
    # Sachen auf das Spielfeld malen.
    # Wir betrachten ein Element der Liste Feld als 'zeile', was eine Menge von 1 und 0 ist
    for zeile in feld:

        # Durchlauf über das Element in 'zeile'
        for i in range(0, len(zeile) - 1):
            pos = zeile[i]  # 'pos' repräsentiert ein Element in zeile entweder 1 oder 0
            # wir wollen eine Wand lassen für den 1 und die Straße für den 0, dann die länge x und die Breite y der Wand wird inkrementiert bis die dimension des Bildschirm.
            if pos == "1":
                coord.add((x, y))  # save all the positions of Blocks
                screen.blit(stein, (x, y))
                x += stein.get_width()

            else:
                x += stein.get_width()
        x = 0
        y += stein.get_height()
    #pygame.display.update()
    return coord, print(coord)  # return the positions of Blocks

#Menu
runMenu = True
runGame = True
champ =0
while runMenu:
    pos = pygame.mouse.get_pos()
    keys = pygame.key.get_pressed()
    screen.fill((255, 255, 255))
    bout1 = pygame.draw.rect(screen, ('green'), (150, 150, 200, 50))
    bout2 = pygame.draw.rect(screen, ('blue'), (0,0, 200, 50))
    if bout1.collidepoint(pos):
        bout1 = pygame.draw.rect(screen, ('orange'), (150, 150, 200, 50))
        if pygame.mouse.get_pressed()[0] == 1:
            pygame.time.delay(1000)
            champ = 1
            runMenu = False
    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            # Game is over

            sys.exit()


# Die Spielschleife(Das Zentrale Element des Spiels)
while runGame:


    spieler()
    draw_spielfeld(champ)
    screen.blit(surface, (0, 0))

    #print(coord)

    pygame.time.Clock().tick(fps)
    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            # Game is over
            runGame = False
            sys.exit()