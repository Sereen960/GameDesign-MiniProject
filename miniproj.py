import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dino Jump Game 🦖")

# Colors
SKY_BLUE = (135, 206, 235)
GREEN = (34, 139, 34)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
DARK_GREEN = (0, 100, 0)

# Clock
clock = pygame.time.Clock()

# Load and scale Dino image (medium size)
dino_img = pygame.image.load("dino.png")
dino_width, dino_height = 60, 60
dino_img = pygame.transform.scale(dino_img, (dino_width, dino_height))

# Font
font = pygame.font.SysFont(None, 35)

def draw_ground():
    """Draws a green ground strip at the bottom."""
    pygame.draw.rect(screen, GREEN, (0, HEIGHT - 50, WIDTH, 50))

def draw_cactus(x, y, width, height):
    """Draw a cactus shape with variable size."""
    pygame.draw.rect(screen, DARK_GREEN, (x, y - height, width, height))
    pygame.draw.rect(screen, DARK_GREEN, (x - width//2, y - height//2, width//2, height//4))
    pygame.draw.rect(screen, DARK_GREEN, (x + width, y - (height//2) + 10, width//2, height//4))

def draw_cloud(x, y, size):
    """Draw fluffy white cloud."""
    pygame.draw.circle(screen, WHITE, (x, y), size)
    pygame.draw.circle(screen, WHITE, (x + size, y + 5), size + 5)
    pygame.draw.circle(screen, WHITE, (x + size * 2, y), size)

def game_loop():
    # Game variables
    dino_x = 50
    dino_y = HEIGHT - dino_height - 50
    dino_vel_y = 0
    gravity = 1
    is_jumping = False

    # Cactus variables
    cactus_x = WIDTH
    cactus_y = HEIGHT - 50
    cactus_speed = 7
    cactus_width = random.randint(15, 25)
    cactus_height = random.randint(40, 70)

    # Clouds (create multiple)
    clouds = []
    for i in range(4):
        clouds.append({
            "x": random.randint(0, WIDTH),
            "y": random.randint(30, 120),
            "size": random.randint(15, 25),
            "speed": random.uniform(1, 2)
        })

    score = 0
    game_over = False

    while True:
        clock.tick(60)
        screen.fill(SKY_BLUE)  # Sky background

        # Move and draw clouds
        for cloud in clouds:
            cloud["x"] -= cloud["speed"]
            if cloud["x"] < -60:  # Reappear from right side
                cloud["x"] = WIDTH + random.randint(50, 200)
                cloud["y"] = random.randint(30, 120)
                cloud["size"] = random.randint(15, 25)
            draw_cloud(int(cloud["x"]), int(cloud["y"]), cloud["size"])

        draw_ground()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        
        keys = pygame.key.get_pressed()
        
        if not game_over:
            # Jump
            if keys[pygame.K_SPACE] and not is_jumping:
                dino_vel_y = -17
                is_jumping = True
            
            # Dino jump physics
            dino_y += dino_vel_y
            dino_vel_y += gravity
            if dino_y >= HEIGHT - dino_height - 50:
                dino_y = HEIGHT - dino_height - 50
                is_jumping = False
            
            # Move cactus
            cactus_x -= cactus_speed
            if cactus_x < -cactus_width:
                cactus_x = WIDTH + random.randint(100, 300)
                cactus_width = random.randint(15, 25)
                cactus_height = random.randint(40, 70)
                score += 1
            
            # Collision detection
            dino_rect = pygame.Rect(dino_x, dino_y, dino_width, dino_height)
            cactus_rect = pygame.Rect(cactus_x, cactus_y - cactus_height, cactus_width, cactus_height)
            if dino_rect.colliderect(cactus_rect):
                game_over = True
        
        else:
            # Display Game Over message
            game_over_text = font.render("Game Over! Press R to Restart", True, BLACK)
            screen.blit(game_over_text, (WIDTH//2 - 200, HEIGHT//2 - 20))
            if keys[pygame.K_r]:
                return  # Restart game
        
        # Draw objects
        if not game_over:
            screen.blit(dino_img, (dino_x, dino_y))
            draw_cactus(cactus_x, cactus_y, cactus_width, cactus_height)
        
        # Draw score
        score_text = font.render(f"Score: {score}", True, BLACK)
        screen.blit(score_text, (10, 10))
        
        pygame.display.update()

# Run the game
while True:
    game_loop()
