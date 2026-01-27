import pygame as pg
#import sys
import constants as con
#----------initialise---------
pg.init()
pg.font.init()
#------------------screen---------------------
screen = pg.display.set_mode((con.WIDTH, con.HEIGHT))
pg.display.set_caption("Virus Simulator")
clock = pg.time.Clock()

font = pg.font.SysFont(None, 24)
running = True
current_page = 'launch_page'

launch_button_size = 200
launch_button_rect = pg.Rect(
    (con.WIDTH - launch_button_size) // 2,
    (con.HEIGHT - launch_button_size) // 2,
    launch_button_size,
    launch_button_size
)

#----button class------------
class Button:
    def __init__(self, txt, x_pos, y_pos, pWidth, pHeight, screen, colour, enabled=True, no_hover=False):
        self.text = txt #text in button
        self.x_pos = x_pos # x co-ord of button
        self.y_pos = y_pos # y co-ord of button
        self.width = pWidth # width of button
        self.height = pHeight # height of button
        self.screen = screen # which surface to render the button on
        self.base_colour = colour  # Store original color
        self.current_colour = colour  # Current display color
        self.enabled = enabled #New parameter to disable buttons
        self.no_hover = no_hover  # New parameter to disable hover effects
        self.button = pg.Rect(x_pos, y_pos, pWidth, pHeight) # create a rectangular button
        self.is_hovered = False # boolean flag to see if the button is being hovered over
        self.is_clicked = False # boolean flag to see if the button is being clicked
        self.click_timer = 0 # click delays
        self.font = font # font of text of button

    def update(self):
        mouse_pos = pg.mouse.get_pos()

        # Check if mouse is hovering over button
        self.is_hovered = self.button.collidepoint(mouse_pos) and not self.no_hover

        # Update click timer
        if self.is_clicked:
            self.click_timer -= 1
            if self.click_timer <= 0:
                self.is_clicked = False

        # Determine current color based on state
        if self.is_clicked and not self.no_hover:
            # Clicked state - darker color (only if hover is enabled)
            self.current_colour = self.darken_color(self.base_colour, 0.3)
        elif self.is_hovered and not self.no_hover:
            # Hovered state - lighter color (only if hover is enabled)
            self.current_colour = self.lighten_color(self.base_colour, 0.2)
        else:
            # Normal state
            self.current_colour = self.base_colour

    def lighten_color(self, color, factor=0.2):
        """Make a color lighter"""
        r, g, b = color
        return (
            min(255, int(r + (255 - r) * factor)),
            min(255, int(g + (255 - g) * factor)),
            min(255, int(b + (255 - b) * factor))
        )

    def darken_color(self, color, factor=0.3):
        """Make a color darker"""
        r, g, b = color
        return (
            max(0, int(r * (1 - factor))),
            max(0, int(g * (1 - factor))),
            max(0, int(b * (1 - factor)))
        )

    def draw(self):
        # Update button state
        self.update()

        # Draw button background with current color
        pg.draw.rect(self.screen, self.current_colour, self.button)

        # Draw button border - thicker when hovered (if hover is enabled)
        if self.no_hover:
            border_width = 2
            border_color = con.BLACK
        else:
            border_width = 3 if self.is_hovered else 2
            border_color = con.BLUE if self.is_hovered else con.BLACK
        pg.draw.rect(self.screen, border_color, self.button, border_width)

        # Render text - white when clicked for better contrast (only if hover is enabled)
        if self.is_clicked and not self.no_hover:
            text_color = con.WHITE
        else:
            text_color = con.BLACK
        text_surface = self.font.render(self.text, True, text_color)

        # Center text in button
        text_x = self.x_pos + (self.width // 2) - (text_surface.get_width() // 2)
        text_y = self.y_pos + (self.height // 2) - (text_surface.get_height() // 2)

        self.screen.blit(text_surface, (text_x, text_y))

    def check_click(self, mouse_pos):
        """Check if button was clicked and return True if it was"""
        if self.button.collidepoint(mouse_pos) and self.enabled:
            if not self.no_hover:  # Only show click effect if hover is enabled
                self.is_clicked = True
                self.click_timer = 10  # Show clicked state for 10 frames
            return True
        return False
#------------slider class---------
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


# Create buttons list with different colors
start_y = 180
menuButtonsArr = [
    Button('EXPLANATION', con.WIDTH // 2 - 570, start_y,
           400, 500, screen, con.WHITE,enabled=False, no_hover=True),
                                                #made change here, disabled button, disabled hover
    Button('HISTORIC VIRUS',
           con.WIDTH // 2 - 150, start_y + 80,
           300, 60, screen, con.PANEL_COLOUR),

    Button('CUSTOM VIRUS',
           con.WIDTH // 2 - 150, start_y + 160,
           300, 60, screen, con.BLUE),

    Button('INSTRUCTIONS',
           con.WIDTH // 2 + 170, start_y,
           400, 500, screen, con.DARK_GREEN, enabled=False, no_hover=True),
]                                                #made change here, disabled button, disabled hover
#nav buttons:
backButton = Button('BACK', 150,(con.HEIGHT-50),120,40,screen,con.GREEN,True)
nextButton = Button('NEXT', (con.WIDTH-150),(con.HEIGHT-50),120,40,screen,con.GREEN,True)
saveButton = Button('SAVE', (con.WIDTH-300),(con.HEIGHT-50),120,40,screen,con.GREEN,True)

sliders_x =con.X_center+650 #x co-ord of sliders to be place
sliders_y =con.Y_center #y co-ord of sliders to be placed
#array of sliders
customSlidersArr = [
            Slider((sliders_x, sliders_y), (500, 20), 0.5, 0, 100 ,'Label1', True),
Slider((sliders_x, sliders_y+75), (500, 20), 0.5, 0, 100,'Label2'),
Slider((sliders_x, sliders_y+150), (500, 20), 0.5, 0, 100,'Label3', True),
Slider((sliders_x, sliders_y+225), (500, 20), 0.5, 0, 100,'Label4'),
Slider((sliders_x, sliders_y+300), (500, 20), 0.5, 0, 100,'Label5')
        ]

historicSlidersArr = [Slider((sliders_x-650, sliders_y), (500, 20), 0.5, 0, 100 ,'Label1', True),
Slider((sliders_x-650, sliders_y+75), (500, 20), 0.5, 0, 100,'Label2'),
]

def draw_launch_page():
    """Draw the launch page with a start button"""
    # Fill page with background colour
    screen.fill(con.BG)

    # Draw Start Button background
    pg.draw.rect(screen, con.GREEN, launch_button_rect)
    pg.draw.rect(screen, con.BLACK, launch_button_rect, 2)

    # Calculate center of button for triangle
    cx = launch_button_rect.x + launch_button_rect.width // 2
    cy = launch_button_rect.y + launch_button_rect.height // 2
    triangle_size = 70

    # Create triangle points (play symbol)
    points = [
        (cx - triangle_size // 2 - 10, cy - triangle_size),
        (cx - triangle_size // 2 - 10, cy + triangle_size),
        (cx + triangle_size - 10, cy)
    ]

    # Draw triangle
    pg.draw.polygon(screen, con.DARK_GREEN, points)

    # Highlight button on hover
    if launch_button_rect.collidepoint(pg.mouse.get_pos()):
        pg.draw.rect(screen, (0, 180, 0), launch_button_rect, 5)

def draw_menu_page():
    screen.fill(con.BG)
    for btn in menuButtonsArr:
        btn.draw()

def draw_custom_virus_page():
    mouse_pos = pg.mouse.get_pos()
    mouse = pg.mouse.get_pressed()

    screen.fill(con.BG)
    for slider in customSlidersArr:
        if slider.slider_bar.collidepoint(mouse_pos) and mouse[0]:#if mouse clicked on slider bar
            slider.move_slider(mouse_pos)#move slider knob
        slider.render(screen)#display slider
        slider.display_value(screen)#display slider value
    backButton.draw()
    saveButton.draw()
    nextButton.draw()

def draw_historical_page():
    mouse_pos = pg.mouse.get_pos()
    mouse = pg.mouse.get_pressed()

    screen.fill(con.BG)
    for slider in historicSlidersArr:
        if slider.slider_bar.collidepoint(mouse_pos) and mouse[0]:
            slider.move_slider(mouse_pos)
        slider.render(screen)
        slider.display_value(screen)
    backButton.draw()
    saveButton.draw()
    nextButton.draw()

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

        if event.type == pg.MOUSEBUTTONDOWN:

            if current_page == 'launch_page':
                if launch_button_rect.collidepoint(event.pos):
                    current_page = 'menu_page'
            elif current_page == 'menu_page':
                for btn in menuButtonsArr:
                    if btn.check_click(event.pos):
                        if btn.text == 'CUSTOM VIRUS':
                            current_page = 'custom_virus'
                        elif btn.text == 'HISTORIC VIRUS':
                            current_page ='historical_virus'
            elif current_page == 'custom_virus':
                mouse_pos = pg.mouse.get_pos()
                mouse = pg.mouse.get_pressed()
                if mouse[0]:
                    if backButton.check_click(mouse_pos):
                        current_page = 'menu_page'
            elif current_page == 'historical_virus':
                mouse_pos = pg.mouse.get_pos()
                mouse = pg.mouse.get_pressed()
                if mouse[0]:
                    if backButton.check_click(mouse_pos):
                        current_page = 'menu_page'
                        #current_page = 'menu_page'


    # Draw current page
    if current_page == 'launch_page':
        draw_launch_page()
    elif current_page == 'menu_page':
        draw_menu_page()
    elif current_page == 'custom_virus':
        draw_custom_virus_page()
    elif current_page == 'historical_virus':
        draw_historical_page()

    pg.display.update()
    clock.tick(60)

pg.quit()
#sys.exit()