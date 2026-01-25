import pygame as pg
import sys
import constants as con

pg.init()

# Window
screen = pg.display.set_mode((1200 , 700))
pg.display.set_caption("Start Screen")

clock = pg.time.Clock()

# Colours
GREY = (200, 200, 200)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 200, 100)
BLACK = (0, 0, 0)

# Square (button)
SQUARE_SIZE = 160
square_rect = pg.Rect(
    (1200 - SQUARE_SIZE) // 2,
    (700 - SQUARE_SIZE) // 2,
    SQUARE_SIZE,
    SQUARE_SIZE
)

# Triangle (play icon)
cx, cy = square_rect.center
triangle_points = [
    (cx - 30, cy - 45),
    (cx - 30, cy + 45),
    (cx + 45, cy)
]

running = True
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

        # Exit on ANY mouse click anywhere
        if event.type == pg.MOUSEBUTTONDOWN:
            running = False

    screen.fill(GREY)

    # Draw square
    pg.draw.rect(screen, GREEN, square_rect)
    pg.draw.rect(screen, BLACK, square_rect, 2)

    # Draw play triangle
    pg.draw.polygon(screen, DARK_GREEN, triangle_points)

    pg.display.flip()
    clock
