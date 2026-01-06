import pygame
import sys

# Initialize pygame
pygame.init()

# Create window
screen = pygame.display.set_mode((400, 300))
pygame.display.set_caption("My First Pygame Window")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Font
font = pygame.font.SysFont("arial", 30)

# Text
text = font.render("Hello Pygame!", True, BLACK)
text_rect = text.get_rect(center=(200, 150))

# Main loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(WHITE)
    screen.blit(text, text_rect)
    pygame.display.update()

pygame.quit()
sys.exit()
