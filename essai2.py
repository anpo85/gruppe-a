# import pygame
# pygame.init()
#
# # Paramètres de l'affichage
# screen = pygame.display.set_mode((800, 600))
#
# # Couleurs
# black = (0, 0, 0)
# white = (255, 255, 255)
#
# # Liste des balles
# bullets = []
#
# # Boucle principale
# running = True
# while running:
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False
#         elif event.type == pygame.KEYDOWN:
#             if event.key == pygame.K_SPACE:
#                 # Ajouter une nouvelle balle à la position (400, 500)
#                 bullets.append([400, 500])
#
#     # Mettre à jour les positions des balles
#     for bullet in bullets:
#         bullet[1] -= 5  # La balle monte de 5 pixels
#
#     # Supprimer les balles hors écran
#     bullets = [bullet for bullet in bullets if bullet[1] > 0]
#
#     # Remplir l'écran de noir
#     screen.fill(black)
#
#     # Dessiner toutes les balles
#     for bullet in bullets:
#         pygame.draw.rect(screen, white, pygame.Rect(bullet[0], bullet[1], 5, 10))
#
#     # Mettre à jour l'affichage
#     pygame.display.flip()
#
# pygame.quit()


import pygame
pygame.init()

# Paramètres de l'affichage
screen = pygame.display.set_mode((800, 600))

# Couleurs
black = (0, 0, 0)
white = (255, 255, 255)

# Position initiale du joueur
player_pos = [400, 500]
player_size = [50, 50]

# Liste des balles
bullets = []

# Boucle principale
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                # Ajouter une nouvelle balle à la position du joueur
                bullets.append([player_pos[0] + player_size[0] // 2, player_pos[1]])

    # Gérer les touches pour déplacer le joueur
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_pos[0] -= 1
    if keys[pygame.K_RIGHT]:
        player_pos[0] += 1

    # Mettre à jour les positions des balles
    for bullet in bullets:
        bullet[1] -= 1  # La balle monte de 5 pixels

    # Supprimer les balles hors écran
    #bullets = [bullet for bullet in bullets if bullet[1] > 0]

    # Remplir l'écran de noir
    screen.fill(black)

    # Dessiner le joueur
    pygame.draw.rect(screen, white, pygame.Rect(player_pos[0], player_pos[1], *player_size))

    # Dessiner toutes les balles
    for bullet in bullets:
        pygame.draw.rect(screen, white, pygame.Rect(bullet[0], bullet[1], 5, 10))

    # Mettre à jour l'affichage
    pygame.display.flip()

#pygame.quit()
