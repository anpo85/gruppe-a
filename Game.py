import pygame
import sys


#initialisation of pygame
pygame.init()

#screen
hohe = 380
breite = 852
screen = pygame.display.set_mode((breite, hohe))
pygame.display.set_caption("First Game")

#Spieler Carracteriter
#background
bg = pygame.image.load('../PygameProject/bilder/bg20.png')
cover = pygame.image.load('../PygameProject/bilder/vg.png')
cover_test = True
#sprite
standing = pygame.image.load('../PygameProject/bilder/standing.png')
#beweglinks = [pygame.image.load('bilder/L1.png'),pygame.image.load('bilder/L2.png'),pygame.image.load('bilder/L3.png'),pygame.image.load('bilder/L4.png'),pygame.image.load('bilder/L5.png'),pygame.image.load('bilder/L6.png'),pygame.image.load('bilder/L7.png'),pygame.image.load('bilder/L8.png')]
#bewegrecht =[pygame.image.load('bilder/R1.png'),pygame.image.load('bilder/R2.png'),pygame.image.load('bilder/R3.png'),pygame.image.load('bilder/R4.png'),pygame.image.load('bilder/R5.png'),pygame.image.load('bilder/R6.png'),pygame.image.load('bilder/R7.png'),pygame.image.load('bilder/R8.png')]
#bewegup = [pygame.image.load('bilder/UP1.png'),pygame.image.load('bilder/UP2.png'),pygame.image.load('bilder/UP1.png'),pygame.image.load('bilder/UP3.png'),pygame.image.load('bilder/UP1.png'),pygame.image.load('bilder/UP2.png'),pygame.image.load('bilder/UP1.png'),pygame.image.load('bilder/UP3.png')]
#bewegdown =[pygame.image.load('bilder/DW1.png'),pygame.image.load('bilder/DW2.png'),pygame.image.load('bilder/DW1.png'),pygame.image.load('bilder/DW3.png'),pygame.image.load('bilder/DW1.png'),pygame.image.load('bilder/DW2.png'),pygame.image.load('bilder/DW1.png'),pygame.image.load('bilder/DW3.png')]
movecount =0 #count the move to maintain the index in range

mup = [pygame.image.load('../PygameProject/bilder/new/up1.png'), pygame.image.load(
    '../PygameProject/bilder/new/up2.png'), pygame.image.load('../PygameProject/bilder/new/up3.png'), pygame.image.load(
    '../PygameProject/bilder/new/up4.png'), pygame.image.load('../PygameProject/bilder/new/up5.png'), pygame.image.load(
    '../PygameProject/bilder/new/up6.png'), pygame.image.load('../PygameProject/bilder/new/up7.png'), pygame.image.load(
    '../PygameProject/bilder/new/up8.png')]
mdown = [pygame.image.load('../PygameProject/bilder/new/dw1.png'), pygame.image.load(
    '../PygameProject/bilder/new/dw2.png'), pygame.image.load('../PygameProject/bilder/new/dw3.png'), pygame.image.load(
    '../PygameProject/bilder/new/dw4.png'), pygame.image.load('../PygameProject/bilder/new/dw5.png'), pygame.image.load(
    '../PygameProject/bilder/new/dw6.png'), pygame.image.load('../PygameProject/bilder/new/dw7.png'), pygame.image.load(
    '../PygameProject/bilder/new/dw8.png')]

mleft = [pygame.image.load('../PygameProject/bilder/new/lf1.png'), pygame.image.load(
    '../PygameProject/bilder/new/lf2.png'), pygame.image.load('../PygameProject/bilder/new/lf3.png'), pygame.image.load(
    '../PygameProject/bilder/new/lf4.png'), pygame.image.load('../PygameProject/bilder/new/lf5.png'), pygame.image.load(
    '../PygameProject/bilder/new/lf6.png'), pygame.image.load('../PygameProject/bilder/new/lf7.png'), pygame.image.load(
    '../PygameProject/bilder/new/lf8.png'), ]
mright = [pygame.image.load('../PygameProject/bilder/new/rg1.png'), pygame.image.load(
    '../PygameProject/bilder/new/rg2.png'), pygame.image.load('../PygameProject/bilder/new/rg3.png'), pygame.image.load(
    '../PygameProject/bilder/new/rg4.png'), pygame.image.load('../PygameProject/bilder/new/rg5.png'), pygame.image.load(
    '../PygameProject/bilder/new/rg6.png'), pygame.image.load('../PygameProject/bilder/new/rg7.png'), pygame.image.load(
    '../PygameProject/bilder/new/rg8.png')]
left = False
right = False
up = False
down = True
#move's speed
speed = 1

#fled obejekt
bric = pygame.image.load('../PygameProject/bilder/bric1.png')

#starting location
x=200
y=hohe-64

#clock
clock = pygame.time.Clock()

#redraw the screen
def drawscreen():


    global movecount
    screen.blit(bg, (0, 0))
    if movecount +1 >= 24:
        movecount = 0
    if left:
        screen.blit(mleft[movecount//3],(x,y))# 3 images per frame
        movecount += 1
    elif right:
        screen.blit(mright[movecount//3],(x,y))
        movecount += 1
    elif down:
        screen.blit(mdown[movecount//3],(x,y))
        movecount += 1
    elif up:
        screen.blit(mup[movecount//3],(x,y))
        movecount += 1


    #refresh the screen
    pygame.display.update()

#field Objekt
a1, b1 =0,0
with open("../PygameProject/spielfel_construct", 'r') as f:
    feld = f.readlines()
def mur(a,b):
    global feld
    colpos=[]
    for line in feld:
        for stelle in line:
            if stelle == '1':
                a +=bric.get_width()
                colpos.append((a,b))

            if stelle == '\n':
                a= a
            if stelle == '0':
                b= b
        a=0
        b += bric.get_height()
    return colpos

colision = mur(a1, b1)
print(colision)
for (a2,b2) in colision:
    screen.blit(bric,(a2,b2))
    pygame.display.update()

#move

#def move():

#--------------------main loop---------------

while True:
    clock.tick(120)


    #field objet



    # move
    keys = pygame.key.get_pressed()
    if (x,y) not in colision:
        if keys[pygame.K_LEFT]:
            x = max(0, x - speed)
            left = True
            right = False
            up = False
            down = False
        if keys[pygame.K_RIGHT]:
            x = min(breite - 32, x + speed)
            right = True
            left = False
            up = False
            down = False
        if keys[pygame.K_UP]:
            y = max(0, y - speed)
            up = True
            down = False
            left = False
            right = False
        if keys[pygame.K_DOWN]:
            y = min(hohe - 32, y + speed)
            down = True
            left = False
            right = False
            up = False




    drawscreen()

    #End of Programm
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
