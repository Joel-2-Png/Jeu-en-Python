import pygame
import random
import sys

# Initialisation
pygame.init()

# Dimensions
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Attrape les pommes !")

# Couleurs
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)

# FPS
clock = pygame.time.Clock()
FPS = 60

# Font
font = pygame.font.SysFont(None, 36)

def game():
    # Joueur
    player_size = 50
    player_x = WIDTH // 2
    player_y = HEIGHT - player_size
    player_speed = 7

    # Objets
    apple_size = 30
    bomb_size = 30
    fall_speed = 5

    # Listes d’objets
    apples = []
    bombs = []

    # Score
    score = 0

    # Boucle principale
    running = True
    game_over = False

    while True:
        screen.fill(WHITE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if game_over and event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                # Vérifie si clic sur le bouton restart
                if restart_button.collidepoint(mouse_pos):
                    return  # Recommence la fonction game()

        if not game_over:
            # Mouvement joueur
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT] and player_x > 0:
                player_x -= player_speed
            if keys[pygame.K_RIGHT] and player_x < WIDTH - player_size:
                player_x += player_speed

            # Génération aléatoire d’objets
            if random.randint(1, 60) == 1:
                apples.append([random.randint(0, WIDTH-apple_size), -apple_size])
            if random.randint(1, 150) == 1:
                bombs.append([random.randint(0, WIDTH-bomb_size), -bomb_size])

            # Déplacer et dessiner les pommes
            for apple in apples[:]:
                apple[1] += fall_speed
                pygame.draw.rect(screen, GREEN, (*apple, apple_size, apple_size))
                # Collision
                if (player_x < apple[0] + apple_size and
                    player_x + player_size > apple[0] and
                    player_y < apple[1] + apple_size and
                    player_y + player_size > apple[1]):
                    score += 1
                    apples.remove(apple)
                elif apple[1] > HEIGHT:
                    apples.remove(apple)

            # Déplacer et dessiner les bombes
            for bomb in bombs[:]:
                bomb[1] += fall_speed
                pygame.draw.rect(screen, RED, (*bomb, bomb_size, bomb_size))
                # Collision
                if (player_x < bomb[0] + bomb_size and
                    player_x + player_size > bomb[0] and
                    player_y < bomb[1] + bomb_size and
                    player_y + player_size > bomb[1]):
                    game_over = True
                elif bomb[1] > HEIGHT:
                    bombs.remove(bomb)

            # Dessiner joueur
            pygame.draw.rect(screen, BLACK, (player_x, player_y, player_size, player_size))

            # Afficher score
            text = font.render(f"Score: {score}", True, BLACK)
            screen.blit(text, (10, 10))

        else:
            # Afficher Game Over
            over_text = font.render("Game Over!", True, RED)
            screen.blit(over_text, (WIDTH//2 - over_text.get_width()//2, HEIGHT//2 - 50))

            # Bouton Restart
            restart_button = pygame.Rect(WIDTH//2 - 70, HEIGHT//2 + 10, 140, 50)
            pygame.draw.rect(screen, GRAY, restart_button)
            restart_text = font.render("Restart", True, BLACK)
            screen.blit(restart_text, (restart_button.x + 20, restart_button.y + 10))

        pygame.display.flip()
        clock.tick(FPS)

# Lancer le jeu
while True:
    game()
