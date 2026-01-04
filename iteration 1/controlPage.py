import pygame
import sys
import launchPage
import constants as con
# Initialise pygame
pygame.init()

# Create window
screen = pygame.display.set_mode((con.WIDTH, con.HEIGHT))
pygame.display.set_caption("Virus Simulator")


current_page = "launch"
running = True


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
                if current_page == "launch":
                        launchPage.draw_launch_page()
                        if launchPage.button_rect.collidepoint(event.pos):
                            print('start clicked')



    

    if current_page == "launch":
        launchPage.draw_launch_page()
    pygame.display.update()


pygame.quit()
sys.exit()
