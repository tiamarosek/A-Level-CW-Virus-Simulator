from operator import truediv

import pygame as pg
import constants as con

running = True
screen = 'simulation'










while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:  # If user quits, close program
            running = False

        if event.type == pg.MOUSEBUTTONDOWN:
            if screen == "simulation":



    # Draw current page
    if screen == "simulation":
        draw_simulation_page()

    # Update display
    pg.display.update()

pg.quit()