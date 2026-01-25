import pygame as pg
import sys
import constants as con

pg.init()
pg.font.init()

FONT = pg.font.SysFont("arial", 22)

#create window
menu_screen = pg.display.set_mode((con.WIDTH, con.HEIGHT))
pg.display.set_caption('Virus Simulator Menu')

running = True
clock = pg.time.Clock()#set clock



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
        self.font = FONT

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
    buttons = [
        Button('EXPLANATION', con.WIDTH // 2 - 570, start_y,
               400, 500, menu_screen, con.WHITE, no_hover=True),

        Button('HISTORIC VIRUS',
               con.WIDTH // 2 - 150, start_y + 80,
               300, 60, menu_screen, con.PANEL_COLOUR),

        Button('CUSTOM VIRUS',
               con.WIDTH // 2 - 150, start_y + 160,
               300, 60, menu_screen, con.BLUE),

        Button('INSTRUCTIONS',
               con.WIDTH // 2 + 170, start_y,
               400, 500, menu_screen, con.DARK_GREEN, no_hover=True),
    ]

    while running:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
            elif event.type == pg.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                for btn in buttons:
                    if btn.check_click(mouse_pos):
                        print(f"Clicked: {btn.text}")
                        # Add your button actions here
                        if btn.text == 'HISTORIC VIRUS':
                            print("Opening historic virus menu...")
                        elif btn.text == 'CUSTOM VIRUS':
                            print("Opening custom virus creator...")

        # Fill background
        menu_screen.fill(con.BG)

        # Create a bordered box for the title
        title_text = FONT.render('VIRUS SIMULATOR', True, con.BLUE)
        title_width = title_text.get_width() + 80  # Add padding
        title_height = title_text.get_height() + 30  # Add padding
        title_box_x = con.WIDTH // 2 - title_width // 2
        title_box_y = title_pos_y - 10

        # Draw title box with solid border
        title_box = pg.Rect(title_box_x, title_box_y, title_width, title_height)
        pg.draw.rect(menu_screen, con.WHITE, title_box)  # White background
        pg.draw.rect(menu_screen, con.BLACK, title_box, 4)  # Thick solid border

        # Draw title text centered in the box
        title_x = title_box_x + (title_width // 2) - (title_text.get_width() // 2)
        title_y = title_box_y + (title_height // 2) - (title_text.get_height() // 2)
        menu_screen.blit(title_text, (title_x, title_y))

        # Draw subtitle
        subtitle = FONT.render('SELECT AN OPTION BELOW:', True, con.BLACK)
        subtitle_x = con.WIDTH // 2 - subtitle.get_width() // 2
        menu_screen.blit(subtitle, (subtitle_x, subtitle_pos_y + 55))

        # Draw all buttons
        for btn in buttons:
            btn.draw()

        # Add footer with instructions
        footer = FONT.render('Click buttons to select', True, con.BLACK)
        footer_x = con.WIDTH // 2 - footer.get_width() // 2
        menu_screen.blit(footer, (footer_x, con.HEIGHT - 50))

        pg.display.update()
        clock.tick(60)

    pg.quit()
    sys.exit()