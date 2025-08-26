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

# FPS
clock = pygame.time.Clock()
FPS = 60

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
font = pygame.font.SysFont(None, 36)

# Fonction pour afficher le score
def draw_score():
    text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(text, (10, 10))

# Génération aléatoire d’objets
def spawn_objects():
    if random.randint(1, 60) == 1:
        apples.append([random.randint(0, WIDTH-apple_size), -apple_size])
    if random.randint(1, 150) == 1:
        bombs.append([random.randint(0, WIDTH-bomb_size), -bomb_size])

# Boucle principale
running = True
while running:
    screen.fill(WHITE)
    spawn_objects()
    
    # Événements
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    
    # Mouvement joueur
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_size:
        player_x += player_speed

    # Déplacer et dessiner les pommes
    for apple in apples[:]:
        apple[1] += fall_speed
        pygame.draw.rect(screen, GREEN, (*apple, apple_size, apple_size))
        # Vérifier collision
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
        # Vérifier collision
        if (player_x < bomb[0] + bomb_size and
            player_x + player_size > bomb[0] and
            player_y < bomb[1] + bomb_size and
            player_y + player_size > bomb[1]):
            running = False  # fin du jeu
        elif bomb[1] > HEIGHT:
            bombs.remove(bomb)

    # Dessiner joueur
    pygame.draw.rect(screen, BLACK, (player_x, player_y, player_size, player_size))
    
    draw_score()
    pygame.display.flip()
    clock.tick(FPS)

# Fin du jeu
print(f"Game Over ! Score final: {score}")
pygame.quit()
