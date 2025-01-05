

import pygame
import sys

from pygame.examples.scrap_clipboard import screen

from Game_class import Player1

pygame.init()

# Screen details
screen_width = 1500
screen_height = 800
screen = pygame.display.set_mode((screen_width, screen_height))  # Game screen

# Images for the players
p_top = pygame.image.load('f1/dw1.png')
p_down = pygame.image.load('f2/dw1.png')

# Variables for player movements
up, up2 = False, False
down, down2 = False, False
left, left2 = False, False
right, right2 = False, False



class Player(pygame.sprite.Sprite):
    # Constructor
    def __init__(self, image, posx, posy,life=100, controls = None):
        self.image = image
        self.posx = posx
        self.posy = posy
        self.life = life
        self.controls = controls or {} # dictionaire des controles (up, down , etc...)

    def move(self, screen_width, screen_height):
        """deplacement des joueurs en fonction des touches presses"""
        keys = pygame.key.get_pressed()

        if keys[self.controls.get('up', None)]:
            self.posy = max(32, self.posy - 10)  # Move up
        elif keys[self.controls.get('down', None)]:
            self.posy = min(screen_height - 32, self.posy + 10)  # Move down
        elif keys[self.controls.get('left', None)]:
            self.posx = max(32, self.posx - 10)  # Move left
        elif keys[self.controls.get('right', None)]:
            self.posx = min(screen_width - 32, self.posx + 10)  # Move right


    # Draw the player on the screen
    def draw(self, screen):
        screen.blit(self.image, (self.posx, self.posy))

    def get_rect(self):
        """retourne le rectangle du joueur pour la collision"""
        return self.image.get_rect(topleft = (self.posx, self.posy))


# Ball class
class Ball(pygame.sprite.Sprite):
    def __init__(self, player):
        self.player = player
        self.balls = []



    def bal_move(self, dx, dy):
        """Move the ball in the specified direction"""
        speed = 10
        self.balls.append({'x': self.player.posx +16,
                           'y': self.player.posy +16,
                           'dx': speed * dx,
                           'dy': speed * dy})

    def update_balls(self):
        """met a jour la position de la balle et gere les collision"""
        for ball in self.balls[:]:   #itterer sur une copie pour eviter les pbs lors de la suppresion
            ball['x'] += ball['dx']
            ball['y'] += ball['dy']

            #si la balle sort de l'ecran on l'efface
            if not (0 <= ball['x'] <= screen_width and 0 <= ball['y'] <= screen_height):
                self.balls.remove(ball)
    def draw(self, screen):
        """deplace la balle en fonction de la direction donne"""
        for ball in self.balls:
           pygame.draw.circle(screen, (0, 0, 0), (ball['x'], ball['y'], 5))

    def shoot(self, dx, dy):
               self.bal_move(dx,dy)


    def get_rect(self):
        return  pygame.Rect(self.x -5, self.y -5, 10, 10)



        # Ball collision handling for Player 1
        if self.player == 1:
            for ball in balls[:]:
                #print(touch2)
                ball["x"] += ball["dx"]
                ball["y"] += ball["dy"]

                balle_rect1 = pygame.Rect(ball["x"] - 5, ball["y"] - 5, 10, 10)
                for (a, b) in coord:
                    mur_rect = p1.rect_coll(a, b)
                    if mur_rect.colliderect(balle_rect1) or balle_rect1.colliderect(p2_rect):
                        if balle_rect1.colliderect(p2_rect):
                            touch2 = True  #    if the ball touch the 1e player
                        balls.remove(ball)
                        break

        # Ball collision handling for Player 2
        elif self.player == 2:
            for ball2 in balls2[:]:

                #print(touch1)
                ball2["x"] += ball2["dx"]
                ball2["y"] += ball2["dy"]

                balle_rect2 = pygame.Rect(ball2["x"] - 5, ball2["y"] - 5, 10, 10)
                for (a, b) in coord:

                    mur_rect = p1.rect_coll(a, b)
                    if mur_rect.colliderect(balle_rect2) or balle_rect2.colliderect(p1_rect):
                        if balle_rect2.colliderect(p1_rect):
                            touch1 = True #    if the ball touch the 1e player
                        balls2.remove(ball2)
                        break


    def draw_ball(self):
        """Draw the balls on the screen"""
        if self.player == 1:
            for ball in balls:
                pygame.draw.circle(screen, (0, 0, 0), (ball['x'], ball['y']), 5)
        if self.player == 2:
            for ball2 in balls2:
                pygame.draw.circle(screen, (0, 0, 0), (ball2['x'], ball2['y']), 5)

    def shoot(self, x, y):
        """Manage shooting the ball"""
        global balls

        keys = pygame.key.get_pressed()
        if self.player == 1:
            if keys[pygame.K_SPACE]:
                if up:
                    self.call_ball(0, -1, x + 16, y + 16)
                if down:
                    self.call_ball(0, 1, x + 16, y + 16)
                if left:
                    self.call_ball(-1, 0, x + 16, y + 16)
                if right:
                    self.call_ball(1, 0, x + 16, y + 16)
        elif self.player == 2:
            if keys[pygame.K_KP0]:
                if up2:
                    self.call_ball(0, -1, x + 16, y + 16)
                if down2:
                    self.call_ball(0, 1, x + 16, y + 16)
                if left2:
                    self.call_ball(-1, 0, x + 16, y + 16)
                if right2:
                    self.call_ball(1, 0, x + 16, y + 16)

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

coord = set()
def draw_spielfeld(feld):
    'Draw the Game field in function of the Binary-text file'
    global x, y, stein_rect_col, coord
    x, y = 0, 0
    screen .blit(bg,(0,0))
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
    return coord  # return the positions of Blocks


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

b1 = Ball(player1)
b2 = Ball(player2)

p1, p2 = player1, player2

all_sprites.add(Player1, player2)
all_sprites.add(b1, b2)
bgs = pygame.image.load("bg/bgs"+str(champ)+".png")# created image of the playground ---alternativ solution

while runGame:
        draw_spielfeld(spielfeld_datei(champ))  # play ground
        # screen.blit(bgs, (0, 0))  # ------alternative solution-------------------------


        # p1.draw(screen)
        p1.move(screen_width, screen_height)
        p1.draw(screen)
        p2.move(screen_width, screen_height)
        p2.draw(screen)

        # ball management functions
        # player 1 ball

        keys = pygame.key.get_pressed()
        if not keys[pygame.K_SPACE]:
            continue
        if player1.direction == "up":
            b1.shoot(0, -1)
        elif player1.direction == "down":
            b1.shoot(0, 1)
        elif player1.direction == "left":
            b1.shoot(-1, 0)
        elif player1.direction == "right":
            b1.shoot(1, 0)

        #player 2 balle,0

        if not keys[pygame.K_SPACE]:
            continue
        if player2.direction == "up":
            b2.shoot(0, -1)
        elif player2.direction == "down":
            b2.shoot(0, 1)
        elif player2.direction == "left":
            b2.shoot(-1, 0)
        elif player2.direction == "right":
            b2.shoot(1, 0)




        b1.update_balls()
        b1.draw_ball(screen)
        # player 2

        b2.draw_ball(screen)
        b2.update_balls()

        play()

        pygame.display.update()
        pygame.time.Clock().tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                runGame = False
                sys.exit()

        all_sprites.update()
        all_sprites.draw(screen)
        screen.fill((0,0,0))
        screen.blit(bg, (0,0))
        pygame.display.flip()

pygame.quit()