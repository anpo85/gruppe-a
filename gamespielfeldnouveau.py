import pygame
import sys

from pygame.examples.scrap_clipboard import screen


pygame.init()

# Screen details
screen_width = 1500
screen_height = 800
screen = pygame.display.set_mode((screen_width, screen_height))  # Game screen

# Images for the players
p_top = pygame.image.load('f1/dw1.png')
p_down = pygame.image.load('f2/dw1.png')
balle1 = pygame.image.load("ball_blue.png")
balle2 = pygame.image.load("ball_red.png")


# Variables for player movements
up, up2 = False, False
down, down2 = False, False
left, left2 = False, False
right, right2 = False, False

#class player

class Player(pygame.sprite.Sprite):
    # Constructor
    def __init__(self, image, posx, posy,life=100, controls = None):
        self.image = image
        self.posx = posx
        self.posy = posy
        self.life = life
        self.controls = controls or {} # dictionaire des controles (up, down , etc...)
        self.direction = None # new player direction

    def move(self, screen_width, screen_height):
        """deplacement des joueurs en fonction des touches presses"""
        keys = pygame.key.get_pressed()
        if keys[self.controls.get('up')]:
            self.posy = max(32, self.posy - 10)
            self.direction = "up                "# Move up
        elif keys[self.controls.get('down')]:
            self.posy = min(screen_height - 32, self.posy + 10)  # Move down
            self.direction = "down"
        elif keys[self.controls.get('left')]:
            self.posx = max(32, self.posx - 10)  # Move left
            self.direction ="left"
        elif keys[self.controls.get('right')]:
            self.posx = min(screen_width - 32, self.posx + 10)  # Move right
            self.direction ="right"


    # Draw the player on the screen
    def draw(self, screen):
        screen.blit(self.image, (self.posx, self.posy))

    def get_rect(self):
        """retourne le rectangle du joueur pour la collision"""
        return self.image.get_rect(topleft = (self.posx, self.posy))

    def check_wall_collision (self):
        """gere la collision entre les joueurs"""
        if pygame.sprite.spritecollide(self, walls,False):
            if up:
                self.posy += 10
            if down:
                self.posy -= 10
            if left:
                self.posx += 10
            if right:
                self.posx -= 10



# Ball class
class Ball(pygame.sprite.Sprite):
    def __init__(self, player,image):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.center = (player.posx + player.image.get_width()// 2,
                            player.posy + player.image.get_height// 2)
        self.dx, self.dy = 0, 0
        self.speed = 10
        self.is_active = False

    def shoot(self, dx, dy):
        """initialise la direction et activele tir"""
        if not self.is_active:
            self.dx = dx * self.speed
            self.dy = dy * self.speed
            self.is_active = True
            print("balle tirer dans la direction a la position")

    def update(self, screen_width, screen_weight):
        """met a jour la position de la balle"""
        if  self.is_active:
            self.rect.x += self.dx
            self.rect.y += self.dy
            print("balle active a la position")

           #supression balle a la sortie sur lecran
            if (self.rect.left < 0 or self.rect.right > screen_width or
                self.rect.top < 0 or self.rect.bottom > screen_weight
            ):
                self.is_active = False
                print("balle desactiver car hors de lecran")

    def reset_position(self, player):
        """reinitialise la position de la balle sur le joueur """
        self.rect.center = (player.posx + player.image.get_width()// 2,
                            player.posy + player.image.get_height// 2)
        self.is_active = False

    def draw(self, screen):
        """"Affiche la balle sur lecran est active"""
        if self.is_active:
            screen.blit(self.image, self.rect)



#Class walls (pour gerer facilement le mur)
class Walls(pygame.sprite.Sprite):
    def __init__(self, x, y, image):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect(topleft = (x, y))


surface = pygame.Surface((screen_width, screen_height), pygame.SRCALPHA)  # Manage transparency for collision rectangles

# The remaining code handles loading the field, menu, and game


#------------------spielfeld------------------------
# Spielfeld Datei offnen
spielfelder = ["spielfeld1.txt", "spielfeld2.txt", "spielfeld3.txt"]
champ2=0
bg = pygame.image.load('bg/bg.png')
stein = pygame.image.load('brick/bric20.png')
def spielfeld_datei(f=0):
    with open(spielfelder[f], "r") as f:  # Datei Spielfeld lesen als f und
        feld = f.readlines()  # in der Variable 'feld' speichern. 'feld' ist deswegen eine Liste von aller Element der Datei
    return feld


def draw_spielfeld(feld):
    'Draw the Game field in function of the Binary-text file'
    global x, y, walls
    x, y = 0, 0
    walls.empty()  # Reinitialise les murs
    screen .blit(bg,(0,0))
    for zeile in feld:
        # Durchlauf über das Element in 'zeile'
        for i in range(0, len(zeile) - 1):
            pos = zeile[i]  # 'pos' repräsentiert ein Element in zeile entweder 1 oder 0
            # wir wollen eine Wand lassen für den 1 und die Straße für den 0, dann die länge x und die Breite y der Wand wird inkrementiert bis die dimension des Bildschirm.
            if pos == "1":
               wall = Walls(x, y, stein)
               walls.add(wall)

            x += stein.get_width()

        x = 0
        y += stein.get_height()



def play():
    #global touch1, touch2




    #elif touch2:


    return print(p1.life,p2.life)

#--------Menu-----------------
runMenu = True
runGame = True
champ =0

menu_image = pygame.image.load("menu/menu.jpg")
def menu():
    'this function manage the menu'
    global runMenu, runGame, champ
    pygame.mixer.init()
    #loading of usefull musics

    pygame.mixer.music.load("sound/button/beep4.wav")


    while runMenu:
        #prinnting of text
        show_text(menu_image, 'GURILLA', police='Warning')# title


        pos = pygame.mouse.get_pos()# return the mouse position
        keys = pygame.key.get_pressed()
        screen.blit(menu_image, (0, -100))

        #Buttons for the Choice of the field
        bout1 = pygame.draw.rect(screen, ('dark green'), (50, 500, 150, 50))
        bout2 = pygame.draw.rect(screen, ('dark blue'), (50, 600, 150, 50))
        bout3 = pygame.draw.rect(screen, ('#DED10D'), (50, 700, 150, 50))

        #Texte on Button
        text1= show_text(objekt =screen, text ='Spielfeld 1',size = 20, position=(120, 520), color='white')
        text2 = show_text(objekt =screen, text='Spielfeld 2',size = 20, position=(120, 620), color='white')
        text3 = show_text(objekt =screen, text='Spielfeld 3',size = 20, position=(120, 720), color='white')

        if bout1.collidepoint(pos):

            pygame.draw.rect(screen, ('green'), (50, 500, 150, 50))
            pygame.mixer.music.play(2)
            pygame.mixer.music.set_volume(0.1)

            if pygame.mouse.get_pressed()[0] == 1:
                pygame.time.delay(1000)
                champ = 0
                runMenu = False
        if bout2.collidepoint(pos):
            pygame.draw.rect(screen, ('blue'), (50, 600, 150, 50))
            pygame.mixer.music.play(2)
            pygame.mixer.music.set_volume(0.1)
            if pygame.mouse.get_pressed()[0] == 1:
                pygame.time.delay(1000)
                champ = 1
                runMenu = False
        if bout3.collidepoint(pos):
            pygame.draw.rect(screen, ('#FFF00F'), (50, 700, 150, 50))
            pygame.mixer.music.play(2)
            pygame.mixer.music.set_volume(0.1)
            if pygame.mouse.get_pressed()[0] == 1:
                pygame.time.delay(1000)
                champ = 2
                runMenu = False
        pygame.display.update()

        #close the game
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                # Game is over
                sys.exit()

#title of the game
def show_text(objekt, text='GUERILLA',size=120, color =('#EDDF0E'), position=(750, 250), police ='Arial'):
    'this function simplfy the drawing of tex on screen'
    global menu_image
    game_name =text
    police_local = pygame.font.SysFont(police, size)
    text_surface = police_local.render(game_name, True, color)

    text_rect = text_surface.get_rect()
    objekt.blit(text_surface, text_surface.get_rect(center = position))
menu()


#intances of classes
all_sprites = pygame.sprite.Group()
p1_controls = {'up': pygame.K_w, 'down': pygame.K_s, 'left': pygame.K_a,'right': pygame.K_d}
p2_controls = {'up': pygame.K_UP, 'down': pygame.K_DOWN, 'left': pygame.K_LEFT,'right': pygame.K_RIGHT}
player1 = Player(p_top, 80, 300, controls = p1_controls)
player2 = Player(p_down, 500, 500, controls = p2_controls)

b1 = Ball( player1,balle1)
b2 = Ball(player2, balle2)
walls = pygame.sprite.Group() # creer un groupe pour les murs

p1, p2 = player1, player2

all_sprites.add(Player1, player2)
all_sprites.add(b1, b2)

bgs = pygame.image.load("bg/bgs"+str(champ)+".png")# created image of the playground ---alternativ solution

while runGame:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            runGame = False
            sys.exit()


    #mise a jour des sprites
    all_sprites.update()

    screen.fill((0, 0, 0))
    screen.blit(bg, (0, 0))
    walls.draw(screen)







    draw_spielfeld(spielfeld_datei(champ))  # play ground
    # screen.blit(bgs, (0, 0))  # ------alternative solution-------------------------


    p1.check_wall_collision()
    p2.check_wall_collision()

    # p1.draw(screen)
    p1.move(screen_width, screen_height)
    p1.draw(screen)
    p2.move(screen_width, screen_height)
    p2.draw(screen)

    # ball management functions
    # player 1 ball

    keys = pygame.key.get_pressed()
    if  keys[pygame.K_v]:
        print("touche v presse")
        if p1.direction == "up":
            b1.shoot(0, -1)
        elif p1.direction == "down":
            b1.shoot(0, 1)
        elif p1.direction == "left":
            b1.shoot(-1, 0)
        elif p1.direction == "right":
            b1.shoot(1, 0)

    #player 2 balle,0

    if  keys[pygame.K_l]:
        print("TOUCHE L PRESSE")
        if p2.direction == "up":
            b2.shoot(0, -1)
        elif p2.direction == "down":
            b2.shoot(0, 1)
        elif p2.direction == "left":
            b2.shoot(-1, 0)
        elif p2.direction == "right":
            b2.shoot(1, 0)

    #mise a jour des balles
    b1.update(screen_width, screen_height)
    b2.update(screen_width, screen_height)

    #reinitialise des positions si les balles ne sont pas actives
    if not b1.is_active:
        b1.reset_position(p1)
    if not b2.is_active:
        b2.reset_position(p2)

    b1.draw(screen)
    b2.draw(screen)
    screen.blit(b1.image, b1.rect.topleft)
    screen.blit(b2.image, b2.rect.topleft)


    play()
    pygame.display.flip()
    pygame.display.update()
    pygame.time.Clock().tick(60)

pygame.quit()