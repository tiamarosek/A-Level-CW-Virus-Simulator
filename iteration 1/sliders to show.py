import constants as con
import sys
import pygame as pg

pg.init()
#create window
setParameterScreen = pg.display.set_mode((con.WIDTH, con.HEIGHT))
pg.display.set_caption('Historic Virus')

#slider class
class Slider:
    def __init__(
            self, pos: tuple, size: tuple, init_val: float, min_val:int, max_val: int, label: str, is_int: bool = False):
        self.pos = pos#position of slider
        self.size = size#size of slider
        self.slider_left = (pos[0] - size[0]) // 2 #left of slider bar
        self.slider_right = (pos[0] + size[0]) // 2 #right of slider bar
        self.slider_top = (pos[1] - size[1]) // 2#middle of slider bar
        self.init_val = (self.slider_right - self.slider_left)*init_val #percentage
        self.min_val = min_val#minimum value of slider
        self.max_val = max_val#maximum value of slider
        self.slider_bar = pg.Rect(self.slider_left, self.slider_top, self.size[0], self.size[1]) #create slider bar w/ rectangle
        self.knob_x = self.slider_left #x co-ord of knob centre
        self.knob_y = self.slider_top + size[1] // 2 #y co-ord of knob centre
        self.knob_radius = size[1] // 2 + 4 #knob radius
        self.is_int = is_int #is associated parameter an integer?
        self.label = label #name of parameter to be set
        self.font = pg.font.SysFont(None, 24) #font for label
        self.current_val = self.get_value() #current val of slider

    def render(self,screen):
        """method to render the slider on screen"""
        pg.draw.rect(screen, con.LIGHT_BLUE, self.slider_bar)
        pg.draw.circle(screen, con.BLACK, (self.knob_x, self.knob_y), self.knob_radius)

    def move_slider(self, mouse_pos):
        """method to move the slider on screen"""
        self.knob_x = mouse_pos[0] #set knob centre x_cord to left mouse position
        self.current_val = self.get_value()

    def get_value(self):
        """method to get the current value"""
        val_range = self.slider_right - self.slider_left -1 #calc range of values
        knob_val = self.knob_x - self.slider_left #calc current knob position relative to slider
        return_val = (knob_val/val_range)*(self.max_val - self.min_val) + self.min_val# calc knob value on slider
        if not self.is_int:
            return round(return_val, 2)#round to 2dp
        else:
            return int(return_val) #if value is an integer


    def display_value(self,screen):
        """method to display the current value"""
        text = f"{self.label}: {self.current_val}" #how parameters will be labelled
        text_surface = self.font.render(text, True, con.BLUE)#turn text into image
        screen.blit(text_surface, (self.slider_right + 15, self.slider_top - 4)) #display text

font = pg.font.SysFont(None, 24)



sliders_x =con.X_center+650 #x co-ord of sliders to be place
sliders_y =con.Y_center #y co-ord of sliders to be placed
#array of sliders
sliders = [
            Slider((sliders_x, sliders_y), (500, 20), 0.5, 0, 100 ,'Label1', True),
Slider((sliders_x, sliders_y+75), (500, 20), 0.5, 0, 100,'Label2'),
Slider((sliders_x, sliders_y+150), (500, 20), 0.5, 0, 100,'Label3', True),
Slider((sliders_x, sliders_y+225), (500, 20), 0.5, 0, 100,'Label4'),
Slider((sliders_x, sliders_y+300), (500, 20), 0.5, 0, 100,'Label5')
        ]

running = True
clock = pg.time.Clock()
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    mouse_pos = pg.mouse.get_pos()
    mouse = pg.mouse.get_pressed()

    setParameterScreen.fill(con.BG)
    for slider in sliders:
        if slider.slider_bar.collidepoint(mouse_pos) and mouse[0]:
            slider.move_slider(mouse_pos)
        slider.render(setParameterScreen)
        slider.display_value(setParameterScreen)



#update display
    pg.display.flip()
    clock.tick(60)

pg.quit()
sys.exit()


