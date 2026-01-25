import pygame

pygame.init() #initialise pygame

# Create window
screen = pygame.display.set_mode((1200, 700))
pygame.display.set_caption("Virus Simulator - Launch ")

# Colours
GREY = (200, 200, 200)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 200, 100)
BLACK = (0, 0, 0)


# Create button rectangle
button_size = 200
button_rect = pygame.Rect((1200 - button_size) // 2,
                          (700 - button_size) // 2,
                          button_size, button_size)


def draw_launch_page():
    """Draw the launch page with a start button"""
    # Fill page with background colour
    screen.fill(GREY)
    # Draw Start Button background

    pygame.draw.rect(screen, GREEN, button_rect)
    pygame.draw.rect(screen, BLACK, button_rect, 2)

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
    pygame.draw.polygon(screen, DARK_GREEN, points)

    # Highlight button on hover
    if button_rect.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, (0, 180, 0), button_rect, 5)


# Main loop
current_page = "launch"
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # If user quits, close program
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN: #if the users presses mouses
            if current_page == "launch":
                if button_rect.collidepoint(event.pos): #if mouse pressed on button
                    print('Start button clicked!')


    # Draw current page
    if current_page == "launch":
        draw_launch_page()

    # Update display
    pygame.display.update()

pygame.quit()

