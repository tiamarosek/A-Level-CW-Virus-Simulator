import pygame
import sys
import constants as con


pygame.init() #initialise pygame

# Create window
screen = pygame.display.set_mode((con.WIDTH, con.HEIGHT))
pygame.display.set_caption("Virus Simulator")


# Create button rectangle
button_size = 200
button_rect = pygame.Rect((con.WIDTH - button_size) // 2,
                          (con.HEIGHT - button_size) // 2,
                          button_size, button_size)


def draw_launch_page():
    """Draw the launch page with a start button"""
    # Fill page with background colour
    screen.fill(con.BG)

    # Draw Start Button background
    pygame.draw.rect(screen, con.GREEN, button_rect)
    pygame.draw.rect(screen, con.BLACK, button_rect, 2)

    # Calculate center of button for triangle
    cx = button_rect.x + button_rect.width // 2
    cy = button_rect.y + button_rect.height // 2
    triangle_size = 70

    # Create triangle points (play symbol)
    points = [
        (cx - triangle_size // 2 - 10, cy - triangle_size),
        (cx - triangle_size // 2 - 10, cy + triangle_size),
        (cx + triangle_size - 10, cy)
    ]

    # Draw triangle
    pygame.draw.polygon(screen, con.DARK_GREEN, points)

    # Highlight button on hover
    if button_rect.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, (0, 180, 0), button_rect, 5)


# Main game loop
current_page = "launch"
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # If user quits, close program
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if current_page == "launch":
                if button_rect.collidepoint(event.pos):
                    print('Start button clicked!')


    # Draw current page
    if current_page == "launch":
        draw_launch_page()

    # Update display
    pygame.display.update()

pygame.quit()
sys.exit()
