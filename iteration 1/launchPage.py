import pygame
import constants
#colours
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
BG = (190,190,190)
DARK_GREEN = (0,200,100)

button_size = 200
button_rect= pygame.Rect((constants.WIDTH - button_size) // 2,(constants.HEIGHT - button_size) // 2,button_size, button_size)
screen = pygame.display.set_mode((constants.WIDTH, constants.HEIGHT)) #create button
def draw_launch_page():
    screen.fill(constants.BG) #fill page with background colour

    # Draw Start Button
    pygame.draw.rect(screen, GREEN, button_rect)
    pygame.draw.rect(screen, BLACK, button_rect,2)

    cx = button_rect.x + button_rect.width // 2
    cy = button_rect.y + button_rect.height // 2
    triangle_size = 70
    points = [(cx - triangle_size//2 -10, cy - triangle_size),
              (cx - triangle_size//2 -10, cy + triangle_size),
              (cx + triangle_size -10, cy)]
    pygame.draw.polygon(screen, DARK_GREEN, points)

    if button_rect.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(screen, (0, 180, 0), button_rect, 5) 


draw_launch_page()