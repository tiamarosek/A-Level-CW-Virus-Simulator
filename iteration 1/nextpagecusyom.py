import pygame as pg
import constants as con
import sys
#from slidersworking3 import Slider

pg.init()

screen = pg.display.set_mode((con.WIDTH, con.HEIGHT))
pg.display.set_caption("Virus Simulator")

font_title = pg.font.SysFont(None, 36)
font_label = pg.font.SysFont(None, 22)
font_button = pg.font.SysFont(None, 30)

clock = pg.time.Clock()

class Slider:
    def __init__(
        self,
        centre_y,
        width,
        min_val,
        max_val,
        label,
        screen_width,
        font,
        height=6,
        knob_radius=10,
        is_int=False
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

font = pg.font.SysFont(None, 24)

def draw_panel(rect, radius=0):
    pg.draw.rect(screen, con.PANEL_COLOUR, rect, border_radius=radius)


def draw_text(text, font, colour, centre):
    surface = font.render(text, True, colour)
    rect = surface.get_rect(center=centre)
    screen.blit(surface, rect)


def draw_slider(x, y, width, label):
    draw_text(label, font_label, con.TEXT_RED, (x, y - 18))

    # bar
    pg.draw.rect(screen, con.WHITE, (x, y, width, 10))
    pg.draw.circle(screen, con.BLACK, (x, y + 5), 12)


def draw_page():
    screen.fill(con.BG)

    # ----- LEFT PANEL (EDIT PARAMETERS) -----
    left_panel = pg.Rect(60, 80, 420, 220)
    draw_panel(left_panel)

    draw_text("EDIT PARAMETERS", font_title, con.TEXT_RED,
              (left_panel.centerx, left_panel.top + 25))

    draw_slider(left_panel.left + 40, left_panel.top + 80, 320, "LABEL")
    draw_slider(left_panel.left + 40, left_panel.top + 150, 320, "LABEL")

    Slider(120, 420, 0, 1, "Infection Rate", con.WIDTH, font).draw(screen)
    Slider(170, 420, 0, 1, "Vaccination Rate", con.WIDTH, font).draw(screen)

    # ----- RIGHT PANEL (HISTORICAL VIRUSES) -----
    right_panel = pg.Rect(620, 40, 500, 620)
    draw_panel(right_panel)

    draw_text("SELECT A HISTORICAL VIRUS", font_title, con.TEXT_RED,
              (right_panel.centerx, right_panel.top + 30))

    button_w, button_h = 380, 120
    button_x = right_panel.centerx - button_w // 2

    buttons = [
        ("VIRUS 1", right_panel.top + 80),
        ("VIRUS 2", right_panel.top + 240),
        ("VIRUS 3", right_panel.top + 400),
    ]
    

    for text, y in buttons:
        rect = pg.Rect(button_x, y, button_w, button_h)
        pg.draw.rect(screen, con.BUTTON_COLOUR, rect, border_radius=30)
        draw_text(text, font_button, con.WHITE, rect.center)

running = True
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    draw_page()
    pg.display.flip()
    clock.tick(60)

pg.quit()


