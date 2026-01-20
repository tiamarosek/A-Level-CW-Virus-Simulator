import constants as con
import sys
import pygame as pg

pg.init()

setParameterScreen = pg.display.set_mode((con.WIDTH, con.HEIGHT))
pg.display.set_caption('Historic Virus')



class App:
    def __init__(self):
        self.screen= setParameterScreen
        self.sliders = [
            Slider((con.WIDTH//2, 100), (200, 20), 0.5, 0, 100),
            Slider((con.WIDTH//2, 150), (200, 20), 0.25, 0, 50),
            Slider((con.WIDTH//2, 200), (200, 20), 0.75, -10, 10)
        ]

    def render(self):
        self.screen.fill((con.BG)) 

        for sldr in self.sliders:
            sldr.render(self.screen)

    def events(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                return False
            
            for sldr in self.sliders:
                self.slider.event(event)

        return True

class Slider:
    def __init__(self, pos: tuple, size: tuple, initial_val, min: int, max:int): 
        self.pos = pos
        self.size = size

        self.slider_left_pos = self.pos[0] - (size[0]//2)
        self.slider_right_pos = self.pos[0] - (size[0]//2)
        self.slider_top_pos = self.pos[1] - (size[0]//2)
    
        self.min = min
        self.max = max
        self.initial_val = (self.slider_right_pos, self.slider_left_pos)*10 

        self.container_rect = pg.Rect(self.slider_left_pos,
            self.slider_top_pos,
            self.size[0],
            self.size[1]
        )

        #self.Slider = [slider(UI.cemter, (100,30), 0.5, 0, 100)]

        self.button_rect = pg.Rect(
            self.slider_left_pos + self.initial_val - 5,
            self.slider_top_pos,
            10,
            self.size[1]
        )

    def render(self, app):
        pg.draw.rect(app.screen, "darkgray", self.container_rect)
        pg.draw.rect(app.screen, "blue", self.button_rect)

    def move_slider(self, mouse_pos):
        self.button_rect.centerx = mouse_pos[0]






clock= pg.time.Clock()
app = App()


running = True
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False


    setParameterScreen.fill((con.BG))

    app.render()
    #select_historic.draw(0,5)
    #for sldr in self.Slider:
      #  sldr.render(self.app)
   
    #if slider.container_rect.collidepoint(mouse_pos):
     #   slider.moveslider

    pg.display.update()
    clock.tick(60)





pg.quit()
sys.exit()