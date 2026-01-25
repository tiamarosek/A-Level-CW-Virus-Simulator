import pygame
import sys
import launchPage_working
import constants as con
# Initialise pygame
pygame.init()

# Create window page
screen = pygame.display.set_mode((con.WIDTH, con.HEIGHT))
pygame.display.set_caption("Virus Simulator")


current_page = "launch"
running = True

#main simulation loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: #if user quits , close program
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN: #if mouse clicked on run button, go to menu page
                if current_page == "launch":
                        launchPage_working.draw_launch_page()
                        if launchPage_working.button_rect.collidepoint(event.pos):
                            print('start clicked')



    

    if current_page == "launch":
        launchPage_working.draw_launch_page() #if on launch page, display launch page
    pygame.display.update()


pygame.quit()
sys.exit()
