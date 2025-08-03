import pygame
import sys
import random

pygame.init()

# Dimensions de la fenêtre
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Subway Surfers")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# Couleurs
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (200, 30, 30)
BLUE = (30, 30, 200)

# Joueur
player_width, player_height = 50, 70
player_x = 100
player_y = HEIGHT - player_height - 40  # sol
player_vel_y = 0
gravity = 1
jump_power = 18
is_jumping = False

# Obstacles
obstacle_width, obstacle_height = 40, 60
obstacle_speed = 10
obstacles = []
spawn_timer = 0
spawn_interval = 1500  # ms

score = 0

def draw_player(x, y):
    pygame.draw.rect(screen, BLUE, (x, y, player_width, player_height))

def draw_obstacle(obstacle):
    pygame.draw.rect(screen, RED, obstacle)

def check_collision(player_rect, obstacles):
    for ob in obstacles:
        if player_rect.colliderect(ob):
            return True
    return False

running = True
while running:
    dt = clock.tick(60)  # frame rate, dt en ms
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Gestion des touches
    keys = pygame.key.get_pressed()
    if not is_jumping and keys[pygame.K_SPACE]:
        player_vel_y = -jump_power
        is_jumping = True

    # Appliquer gravité
    player_vel_y += gravity
    player_y += player_vel_y
    if player_y >= HEIGHT - player_height - 40:
        player_y = HEIGHT - player_height - 40
        is_jumping = False
        player_vel_y = 0

    # Créer des obstacles
    spawn_timer += dt
    if spawn_timer > spawn_interval:
        spawn_timer = 0
        obstacle_x = WIDTH
        obstacle_y = HEIGHT - obstacle_height - 40
        obstacles.append(pygame.Rect(obstacle_x, obstacle_y, obstacle_width, obstacle_height))

    # Déplacer les obstacles
    for ob in obstacles:
        ob.x -= obstacle_speed
    # Supprimer obstacles hors écran
    obstacles = [ob for ob in obstacles if ob.x + obstacle_width > 0]

    # Dessiner joueur et obstacles
    player_rect = pygame.Rect(player_x, int(player_y), player_width, player_height)
    draw_player(player_x, int(player_y))
    for ob in obstacles:
        draw_obstacle(ob)

    # Vérifier collision
    if check_collision(player_rect, obstacles):
        text = font.render("Game Over! Score: " + str(score), True, BLACK)
        screen.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2 - 20))
        pygame.display.flip()
        pygame.time.delay(3000)
        running = False

    # Score basé sur le temps
    score += dt // 10
    score_text = font.render("Score: " + str(score), True, BLACK)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()

pygame.quit()
sys.exit()