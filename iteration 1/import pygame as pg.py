import pygame as pg
import sys
import constants as con


pg.init()
pg.font.init()

FONT_LARGE = pg.font.SysFont("arial", 40)
FONT_MEDIUM = pg.font.SysFont("arial", 28)
FONT_SMALL = pg.font.SysFont("arial", 22)


menu_screen = pg.display.set_mode((con.WIDTH, con.HEIGHT))
pg.display.set_caption('Game Menu')

running= True
clock= pg.time.Clock()

#box=pg.Rect(100,100,200,100)



class Button:
    def __init__(self, txt, x_pos, y_pos,  pWidth, pHeight, screen, colour, enabled):
        self.text = txt
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.width = pWidth     #attributes
        self.height = pHeight
        self.screen = screen
        self.colour = colour
        self.enabled = enabled
        self.button = pg.Rect(self.x_pos, self.y_pos , self.width, self.height)

        #
        if pHeight >50:
            self.font = FONT_MEDIUM
        else:
            self.font = FONT_SMALL



    def draw(self):
        pg.draw.rect(self.screen, self.colour,self.button)

        btn = pg.draw.rect(self.screen, self.colour, self.button)
        text = self.font.render(self.text, True, con.BLACK)
        pg.draw.rect(self.screen, self.colour, self.button)
        pg.draw.rect(self.screen, self.colour, self.button, 2) #border
        self.screen.blit(text, (self.x_pos + 3, self.y_pos +3))

title_pos = (con.WIDTH//2, 50)
subtitle_pos = (con.WIDTH//2, 120)

start_y = 180

buttons = [Button('Explanation', con.WIDTH//2 - 200, start_y, 400, 60, menu_screen, con.WHITE, True),
           
           Button('HISTORIC VIRUS', 
           con.WIDTH//2 - 150, start_y + 80, 
           300, 60, menu_screen, con.PANEL_COLOUR,True),
    
    Button('CUSTOM VIRUS', 
           con.WIDTH//2 - 150, start_y + 160, 
           300, 60, menu_screen, con.BLUE,True),
    
    Button('INSTRUCTIONS', 
           con.WIDTH//2 - 150, start_y + 240, 
           300, 60, menu_screen, con.DARK_GREEN, True),]



#buttons
#create_custom = Button('Create your own virus',)
#select_historic = Button('Select a historic virus', 100, 100, 300,60, menu_screen, con.WHITE, True)



while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False


    menu_screen.fill((con.BG))
    #select_historic.draw(0,5)
    title = FONT_LARGE.render('VIRUS SIMULATOR', True, con.BLUE)
    
    menu_screen.blit(title, (con.WIDTH // 2 - 80 // 2,50))
    for btn in buttons:
        
        btn.draw()

    pg.display.update()
    clock.tick(60)





pg.quit()




