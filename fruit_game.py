import pygame
import random

pygame.init()

# Screen settings
width, height = 600, 400
win = pygame.display.set_mode((width, height))
pygame.display.set_caption("Catch the Falling Fruit")

# Colors
white = (255, 255, 255)
black = (0, 0, 0)

# Game clock
clock = pygame.time.Clock()
fps = 60

# Load images
fruit_img = pygame.image.load("pineapple.png")
fruit_img = pygame.transform.scale(fruit_img, (40, 40))

basket_img = pygame.image.load("basket.png")
basket_img = pygame.transform.scale(basket_img, (80, 50))

# Basket settings
basket_x = width // 2
basket_y = height - 60
basket_speed = 7

# Fruit settings
fruit_x = random.randint(0, width - 40)
fruit_y = -40
fruit_speed = 4

# Game variables
score = 0
lives = 3
font = pygame.font.SysFont(None, 36)

# Text rendering
def draw_text(text, x, y, color=black):
    img = font.render(text, True, color)
    win.blit(img, (x, y))

# Game loop
running = True
while running:
    clock.tick(fps)
    win.fill(white)

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Basket movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and basket_x > 0:
        basket_x -= basket_speed
    if keys[pygame.K_RIGHT] and basket_x < width - 80:
        basket_x += basket_speed

    # Move fruit
    fruit_y += fruit_speed

    # Collision detection
    if (basket_y < fruit_y + 40 < basket_y + 50) and (basket_x < fruit_x + 40 and basket_x + 80 > fruit_x):
        score += 1
        fruit_y = -40
        fruit_x = random.randint(0, width - 40)

    # Missed fruit
    if fruit_y > height:
        lives -= 1
        fruit_y = -40
        fruit_x = random.randint(0, width - 40)
        if lives == 0:
            running = False

    # Draw everything
    win.blit(fruit_img, (fruit_x, fruit_y))
    win.blit(basket_img, (basket_x, basket_y))
    draw_text(f"Score: {score}", 10, 10)
    draw_text(f"Lives: {lives}", 500, 10)

    pygame.display.update()

pygame.quit()
