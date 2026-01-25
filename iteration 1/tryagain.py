import constants as con
import sys
import pygame as pg

pg.init()

# Create screen once
screen = pg.display.set_mode((con.WIDTH, con.HEIGHT))
running = True
clock = pg.time.Clock()

# Define screen states
current_screen = 'launch_page' #launch page will be first




class Button:
    def __init__(self, txt, x_pos, y_pos, pWidth, pHeight, colour, enabled=True, no_hover=False):
        self.text = txt
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.width = pWidth
        self.height = pHeight
        self.base_colour = colour
        self.current_colour = colour
        self.enabled = enabled
        self.no_hover = no_hover
        self.button = pg.Rect(x_pos, y_pos, pWidth, pHeight)
        self.is_hovered = False
        self.is_clicked = False
        self.click_timer = 0

        if pHeight > 50:
            self.font = con.FONT_MEDIUM
        else:
            self.font = con.FONT_SMALL

    def update(self):
        mouse_pos = pg.mouse.get_pos()
        self.is_hovered = self.button.collidepoint(mouse_pos) and not self.no_hover

        if self.is_clicked:
            self.click_timer -= 1
            if self.click_timer <= 0:
                self.is_clicked = False

        if self.is_clicked and not self.no_hover:
            self.current_colour = self.darken_color(self.base_colour, 0.3)
        elif self.is_hovered and not self.no_hover:
            self.current_colour = self.lighten_color(self.base_colour, 0.2)
        else:
            self.current_colour = self.base_colour

    def lighten_color(self, color, factor=0.2):
        r, g, b = color
        return (
            min(255, int(r + (255 - r) * factor)),
            min(255, int(g + (255 - g) * factor)),
            min(255, int(b + (255 - b) * factor))
        )

    def darken_color(self, color, factor=0.3):
        r, g, b = color
        return (
            max(0, int(r * (1 - factor))),
            max(0, int(g * (1 - factor))),
            max(0, int(b * (1 - factor)))
        )

    def draw(self, screen):
        self.update()
        pg.draw.rect(screen, self.current_colour, self.button)

        if self.no_hover:
            border_width = 2
            border_color = con.BLACK
        else:
            border_width = 3 if self.is_hovered else 2
            border_color = con.BLUE if self.is_hovered else con.BLACK
        pg.draw.rect(screen, border_color, self.button, border_width)

        if self.is_clicked and not self.no_hover:
            text_color = con.WHITE
        else:
            text_color = con.BLACK
        text_surface = self.font.render(self.text, True, text_color)

        text_x = self.x_pos + (self.width // 2) - (text_surface.get_width() // 2)
        text_y = self.y_pos + (self.height // 2) - (text_surface.get_height() // 2)
        screen.blit(text_surface, (text_x, text_y))

    def check_click(self, mouse_pos):
        if self.button.collidepoint(mouse_pos) and self.enabled:
            if not self.no_hover:
                self.is_clicked = True
                self.click_timer = 10
            return True
        return False

class Slider:
    def __init__(self, centre_y, width, min_val, max_val, label, screen_width, font, height=6, knob_radius=10, is_int=False):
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
            if abs(event.pos[0] - self.knob_x) <= self.knob_radius and abs(event.pos[1] - self.y) <= self.knob_radius:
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
        pg.draw.rect(screen, (180, 180, 180), (self.x, self.y - self.height // 2, self.width, self.height), border_radius=3)
        pg.draw.circle(screen, (50, 50, 50), (int(self.knob_x), self.y), self.knob_radius)
        label_surface = self.font.render(f"{self.label}: {self.value:.2f}", True, (0, 0, 0))
        screen.blit(label_surface, (self.x, self.y - 35))

# ============ LAUNCH PAGE ============
def draw_launch_page():
    """Draw the launch page with a start button"""
    global current_screen

    screen.fill(con.BG)

    # Create button rectangle
    launch_button_size = 200
    launch_button_rect = pg.Rect((con.WIDTH - launch_button_size) // 2,
                                 (con.HEIGHT - launch_button_size) // 2,
                                 launch_button_size, launch_button_size)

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

    # Check for clicks
    mouse_pos = pg.mouse.get_pos()
    mouse_clicked = False

    for event in pg.event.get():
        if event.type == pg.QUIT:
            return False
        if event.type == pg.MOUSEBUTTONDOWN:
            mouse_clicked = True

    if mouse_clicked and launch_button_rect.collidepoint(mouse_pos):
        current_screen = 'menu_page'
        print('Start button clicked!')

    pg.display.update()
    return True

# ============ MENU PAGE ============
# Create menu buttons
title_pos_y = 50
subtitle_pos_y = 120
start_y = 180

menu_buttons = [
    Button('EXPLANATION', con.WIDTH // 2 - 570, start_y, 400, 500, con.WHITE, no_hover=True),
    Button('HISTORIC VIRUS', con.WIDTH // 2 - 150, start_y + 80, 300, 60, con.PANEL_COLOUR),
    Button('CUSTOM VIRUS', con.WIDTH // 2 - 150, start_y + 160, 300, 60, con.BLUE),
    Button('INSTRUCTIONS', con.WIDTH // 2 + 170, start_y, 400, 500, con.DARK_GREEN, no_hover=True),
]

def draw_menu_page():
    """Draw the main menu page"""
    global current_screen

    # Handle events
    for event in pg.event.get():
        if event.type == pg.QUIT:
            return False
        elif event.type == pg.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            for btn in menu_buttons:
                if btn.check_click(mouse_pos):
                    print(f"Clicked: {btn.text}")
                    if btn.text == 'HISTORIC VIRUS':
                        current_screen = 'historic_virus'
                        print("Opening historic virus menu...")
                    elif btn.text == 'CUSTOM VIRUS':
                        current_screen = 'custom_virus'
                        print("Opening custom virus creator...")

    # Fill background
    screen.fill(con.BG)

    # Create a bordered box for the title
    title_text = con.FONT_LARGE.render('VIRUS SIMULATOR', True, con.BLUE)
    title_width = title_text.get_width() + 80
    title_height = title_text.get_height() + 30
    title_box_x = con.WIDTH // 2 - title_width // 2
    title_box_y = title_pos_y - 10

    # Draw title box with solid border
    title_box = pg.Rect(title_box_x, title_box_y, title_width, title_height)
    pg.draw.rect(screen, con.WHITE, title_box)
    pg.draw.rect(screen, con.BLACK, title_box, 4)

    # Draw title text centered in the box
    title_x = title_box_x + (title_width // 2) - (title_text.get_width() // 2)
    title_y = title_box_y + (title_height // 2) - (title_text.get_height() // 2)
    screen.blit(title_text, (title_x, title_y))

    # Draw subtitle
    subtitle = con.FONT_MEDIUM.render('SELECT AN OPTION BELOW:', True, con.BLACK)
    subtitle_x = con.WIDTH // 2 - subtitle.get_width() // 2
    screen.blit(subtitle, (subtitle_x, subtitle_pos_y + 55))

    # Draw all buttons
    for btn in menu_buttons:
        btn.draw(screen)

    # Add footer with instructions
    footer = con.FONT_SMALL.render('Click buttons to select', True, con.BLACK)
    footer_x = con.WIDTH // 2 - footer.get_width() // 2
    screen.blit(footer, (footer_x, con.HEIGHT - 50))

    pg.display.update()
    return True

# ============ CUSTOM VIRUS PAGE ============
font = pg.font.SysFont(None, 24)
custom_sliders = [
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

# Back button for custom virus page
custom_back_button = Button('BACK', 20, con.HEIGHT - 70, 120, 40, con.BUTTON_COLOUR)
custom_save_button = Button('SAVE', con.WIDTH-20, con.HEIGHT - 70, 120, 40, con.BUTTON_COLOUR)
custom_next_button = Button('Next', con.WIDTH-20, con.HEIGHT - 70, 120, 40, con.BUTTON_COLOUR)

def draw_custom_virus_page():
    """Draw the custom virus parameters page"""
    global current_screen

    # Handle events
    for event in pg.event.get():
        if event.type == pg.QUIT:
            return False

        # Handle slider events
        for slider in custom_sliders:
            slider.handle_event(event)

        # Handle back button
        if event.type == pg.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            if custom_back_button.check_click(mouse_pos):
                current_screen = 'menu_page'
                print("Returning to menu...")

    # Draw background
    screen.fill(con.BG)

    # Draw title
    title_font = pg.font.SysFont("arial", 36)
    title_text = title_font.render("Custom Virus Parameters", True, (0, 0, 100))
    screen.blit(title_text, (con.WIDTH // 2 - title_text.get_width() // 2, 30))

    # Draw all sliders
    for slider in custom_sliders:
        slider.draw(screen)

    # Draw buttons
    custom_back_button.draw(screen)
    custom_save_button.draw(screen)
    custom_next_button.draw(screen)

    pg.display.flip()
    return True

# ============ HISTORIC VIRUS PAGE ============
def draw_historic_virus_page():
    """Draw the historic virus page"""
    global current_screen

    # Create a back button for historic page
    historic_back_button = Button('BACK', 20, con.HEIGHT - 70, 120, 40, (100, 100, 200))

    # Handle events
    for event in pg.event.get():
        if event.type == pg.QUIT:
            return False

        if event.type == pg.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            if historic_back_button.check_click(mouse_pos):
                current_screen = 'menu_page'
                print("Returning to menu...")

    # Draw background
    screen.fill(con.BG)

    # Draw title
    title_font = pg.font.SysFont("arial", 36)
    title_text = title_font.render("Historic Virus Parameters", True, (0, 0, 100))
    screen.blit(title_text, (con.WIDTH // 2 - title_text.get_width() // 2, 30))


    # Draw back button
    historic_back_button.draw(screen)

    pg.display.flip()
    return True

# ============ MAIN GAME LOOP ============
while running:
    # Set window caption based on current screen
    if current_screen == 'launch_page':
        pg.display.set_caption("Virus Simulator - Launch")
        running = draw_launch_page()
    elif current_screen == 'menu_page':
        pg.display.set_caption("Virus Simulator - Main Menu")
        running = draw_menu_page()
    elif current_screen == 'custom_virus':
        pg.display.set_caption("Virus Simulator - Custom Virus")
        running = draw_custom_virus_page()
    elif current_screen == 'historic_virus':
        pg.display.set_caption("Virus Simulator - Historic Virus")
        running = draw_historic_virus_page()

    clock.tick(60)

pg.quit()
sys.exit()