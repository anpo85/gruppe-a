import pygame

import sys

from Game import background

breite = 800
hohe = 600

#pygame initialisieren
pygame.init()

#screen des spieles erstellen
screen = pygame.display.set_mode((breite, hohe))
pygame.display.set_caption("GUERILLA")

# Spielfelder erstellen
spielfeld1 = pygame.image.load("bg/bg10.png")
spielfeld2 = pygame.image.load("bg/bg10.png")
spielfeld3 = pygame.image.load("bg/bg10.png")

# Bilder auf die grösse des spielfelds skalieren
spielfeld1 = pygame.transform.scale(spielfeld1, (breite, hohe))
spielfeld2 = pygame.transform.scale(spielfeld2, (breite, hohe))
spielfeld3 = pygame.transform.scale(spielfeld3, (breite, hohe))

def spielfeld_wählen():
    """Affiche les options de terrains et retourne le choix du joueur."""
    font  = pygame.font.Font(None, 36)
    texte = font.render("choisissez un terrain(1, 2, 3)", True,(255,255,255))
    rect_texte = texte.get_rect(center = (breite // 2, 50))

    while True:
        screen.fill((0,0,0))
        screen.blit(texte, rect_texte)

        #dessiner des apercu pour chaque terrain
        font_small = pygame.font.Font(None, 28)
        text_1 = font_small.render("1", True, (255,255,255))
        text_2 = font_small.render("2", True, (255,255,255))
        text_3 = font_small.render("3", True, (255,255,255))

        screen.blit(text_1,(200, 200))
        screen.blit(text_2, (255,255,255))
        screen.blit(text_3, (255,255,255))


        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    return 1
                elif event.key == pygame.K_2:
                    return 2
                elif event.key == pygame.K_3:
                    return 3


#Boucle principale

def main():
    spielfeld_wählen = spielfeld_wählen()

    if spielfeld_wählen == 1:
        background = spielfeld1
    elif spielfeld_wählen == 2:
        background = spielfeld2
    else:
        background = spielfeld3

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()














# Class Player erstellen

























while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()


    screen.fill((0,0,0))




    pygame.display.flip()



pygame.quit()
