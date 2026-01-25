import constants as con
import sys
import pygame as pg

pg.init()
pg.font.init()

running = True
clock = pg.time.Clock()

current_page = 'launch_page'


def draw_launch_page():
    # Create button rectangle
    launch_button_size = 200
    launch_button_rect = pg.Rect((con.WIDTH - launch_button_size) // 2,
                                 (con.HEIGHT - launch_button_size) // 2,
                                 launch_button_size, launch_button_size)
    """Draw the launch page with a start button"""
    # Fill page with background colour
    screen.fill(con.BG)

    # Draw Start Button background
    pg.draw.rect(current_page, con.GREEN, launch_button_rect)
    pg.draw.rect(current_page, con.BLACK, launch_button_rect, 2)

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
    pg.draw.polygon(current_page, con.DARK_GREEN, points)

    # Highlight button on hover
    if launch_button_rect.collidepoint(pg.mouse.get_pos()):
        pg.draw.rect(current_page, (0, 180, 0), launch_button_rect, 5)


# Main game loop

#current_page = "launch"
def display_launch_page():
    launch_button_size = 200
    launch_button_rect = pg.Rect((con.WIDTH - launch_button_size) // 2,
                                 (con.HEIGHT - launch_button_size) // 2,
                                 launch_button_size, launch_button_size)
    for event in pg.event.get():
        if event.type == pg.QUIT:  # If user quits, close program
            running = False
        current_page = "launch"
        pg.display.set_caption("Launch Page")
        if event.type == pg.MOUSEBUTTONDOWN:
            if current_page == "launch":
                if launch_button_rect.collidepoint(event.pos):
                    screen='menu_page'
                    print('Start button clicked!')


    # Draw current page
    if current_page == "launch":
        draw_launch_page()
    # Update display

#    pg.display.update()




font = pg.font.SysFont(None, 24) #put in con???
screen = pg.display.set_mode((con.WIDTH, con.HEIGHT))#create screen

FONT_LARGE = pg.font.SysFont("arial", 40)
FONT_MEDIUM = pg.font.SysFont("arial", 28)
FONT_SMALL = pg.font.SysFont("arial", 22)

#menu_screen = pg.display.set_mode((con.WIDTH, con.HEIGHT))
pg.display.set_caption('Virus Simulator Menu')

#button class
class Button:
    def __init__(self, txt, x_pos, y_pos, pWidth, pHeight, screen, colour, enabled=True, no_hover=False):
        self.text = txt
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.width = pWidth
        self.height = pHeight
        self.screen = screen
        self.base_colour = colour  # Store original color
        self.current_colour = colour  # Current display color
        self.enabled = enabled
        self.no_hover = no_hover  # New parameter to disable hover effects
        self.button = pg.Rect(x_pos, y_pos, pWidth, pHeight)
        self.is_hovered = False
        self.is_clicked = False
        self.click_timer = 0

        if pHeight > 50:
            self.font = FONT_MEDIUM
        else:
            self.font = FONT_SMALL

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


# Button positions
title_pos_y = 50
subtitle_pos_y = 120
start_y = 180

# Create buttons list with different colors
buttonsArr = [
    Button('EXPLANATION', con.WIDTH // 2 - 570, start_y,
           400, 500, screen, con.WHITE, no_hover=True),

    Button('HISTORIC VIRUS',
           con.WIDTH // 2 - 150, start_y + 80,
           300, 60, screen, con.PANEL_COLOUR),

    Button('CUSTOM VIRUS',
           con.WIDTH // 2 - 150, start_y + 160,
           300, 60, screen, con.BLUE),

    Button('INSTRUCTIONS',
           con.WIDTH // 2 + 170, start_y,
           400, 500, screen, con.DARK_GREEN, no_hover=True),
]



def displayMenuPage():
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        elif event.type == pg.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            for btn in buttonsArr:
                if btn.check_click(mouse_pos):
                    print(f"Clicked: {btn.text}")
                    # Add your button actions here
                    if btn.text == 'HISTORIC VIRUS':
                        screen = 'historic_virus'
                        print("Opening historic virus menu...")
                    elif btn.text == 'CUSTOM VIRUS':
                        screen = 'custom_virus'
                        print("Opening custom virus creator...")

    # Fill background
    screen.fill(con.BG)

    # Create a bordered box for the title
    title_text = FONT_LARGE.render('VIRUS SIMULATOR', True, con.BLUE)
    title_width = title_text.get_width() + 80  # Add padding
    title_height = title_text.get_height() + 30  # Add padding
    title_box_x = con.WIDTH // 2 - title_width // 2
    title_box_y = title_pos_y - 10

    # Draw title box with solid border
    title_box = pg.Rect(title_box_x, title_box_y, title_width, title_height)
    pg.draw.rect(screen, con.WHITE, title_box)  # White background
    pg.draw.rect(screen, con.BLACK, title_box, 4)  # Thick solid border

    # Draw title text centered in the box
    title_x = title_box_x + (title_width // 2) - (title_text.get_width() // 2)
    title_y = title_box_y + (title_height // 2) - (title_text.get_height() // 2)
    screen.blit(title_text, (title_x, title_y))

    # Draw subtitle
    subtitle = FONT_MEDIUM.render('SELECT AN OPTION BELOW:', True, con.BLACK)
    subtitle_x = con.WIDTH // 2 - subtitle.get_width() // 2
    screen.blit(subtitle, (subtitle_x, subtitle_pos_y + 55))

    # Draw all buttons
    for btn in buttonsArr:
        btn.draw()

    # Add footer with instructions
    footer = FONT_SMALL.render('Click buttons to select', True, con.BLACK)
    footer_x = con.WIDTH // 2 - footer.get_width() // 2
    screen.blit(footer, (footer_x, con.HEIGHT - 50))

    pg.display.update()
    clock.tick(60)




























#class of sliders
class Slider:
    def __init__(
            self,
            centre_y,#centre of screen y val
            width,
            min_val,#range of slider
            max_val,
            label,
            screen_width,
            font,
            height=6,
            knob_radius=10,#knob to move slider
            is_int=False#some sliders float, some int
    ):
        self.width = width
        self.height = height
        self.x = (screen_width - width) // 2
        self.y = centre_y

        self.min = min_val
        self.max = max_val

        self.is_int = is_int

        self.value = min_val
        self.ratio = 0

        self.knob_radius = knob_radius
        self.knob_x = self.x + self.ratio * self.width
        self.dragging = False

        self.label = label
        self.font = font

    def handle_event(self, event):
        if event.type == pg.MOUSEBUTTONDOWN:
            if abs(event.pos[0] - self.knob_x) <= self.knob_radius \
                    and abs(event.pos[1] - self.y) <= self.knob_radius:
                self.dragging = True

        elif event.type == pg.MOUSEBUTTONUP:
            self.dragging = False

        elif event.type == pg.MOUSEMOTION and self.dragging:
            self.knob_x = max(self.x, min(event.pos[0], self.x + self.width))
            self.ratio = (self.knob_x - self.x) / self.width

            raw_value = self.min + self.ratio * (self.max - self.min)

            if self.is_int:
                self.value = int(round(raw_value))
            else:
                self.value = raw_value

        if self.is_int:
            steps = self.max - self.min
            self.ratio = (self.value - self.min) / steps
            self.knob_x = self.x + self.ratio * self.width

    def draw(self, screen):
        # Slider line
        pg.draw.rect(
            screen,
            (180, 180, 180),
            (self.x, self.y - self.height // 2, self.width, self.height),
            border_radius=3
        )

        # Knob
        pg.draw.circle(
            screen,
            (50, 50, 50),
            (int(self.knob_x), self.y),
            self.knob_radius
        )

        # Label + value
        label_surface = self.font.render(
            f"{self.label}: {self.value:.2f}", True, (0, 0, 0)
        )
        screen.blit(
            label_surface,
            (self.x, self.y - 35)
        )



#array of all sliders needed for custom virus
customSlidersArr = [
    Slider(120, 420, 0, 1, "Infection Rate", con.WIDTH, font),
    Slider(170, 420, 0, 1, "Vaccination Rate", con.WIDTH, font),

    Slider(220, 420, 100, 10000, "Population Size", con.WIDTH, font, is_int=True),

    Slider(270, 420, 0, 1, "Compliance Level", con.WIDTH, font),
    Slider(320, 420, 0, 5000, "Hospital Capacity", con.WIDTH, font),
    Slider(370, 420, 0, 0.2, "Mortality Rate", con.WIDTH, font),

    Slider(420, 420, 30, 365, "Immunity Duration (days)", con.WIDTH, font, is_int=True),
    Slider(470, 420, 1, 365, "Duration (days)", con.WIDTH, font, is_int=True),

    Slider(520, 420, 1_000_000, 1_000_000_000_000, "Budget (£)", con.WIDTH, font, is_int=True)
]

#customParameterScreen
def displayCustomParameters():
    pg.display.set_caption('Custom Virus')  # screen caption
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        for slider in customSlidersArr:
            slider.handle_event(event)

    screen.fill((con.BG))

    for slider in customSlidersArr:
        slider.draw(screen)

    pg.display.flip()
    clock.tick(60)


while running == True:
    display_launch_page()
    if screen == 'menu_page':
        displayMenuPage()
    elif screen == 'custom_virus':
        displayCustomParameters()






pg.quit()
sys.exit()


