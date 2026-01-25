import constants as con
import sys
import pygame as pg

pg.init()

setParameterScreen = pg.display.set_mode((con.WIDTH, con.HEIGHT))
pg.display.set_caption('Historic Virus')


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

sliders = [
    Slider(120, 420, 0, 1, "Infection Rate", con.WIDTH, font),
    Slider(170, 420, 0, 1, "Vaccination Rate", con.WIDTH, font),

    Slider(220, 420, 100, 10000, "Population Size", con.WIDTH, font, is_int=True),

    Slider(270, 420, 0, 1, "Compliance Level", con.WIDTH, font),
    Slider(320, 420, 0, 5000, "Hospital Capacity", con.WIDTH, font),
    Slider(370, 420, 0, 0.2, "Mortality Rate", con.WIDTH, font),

    Slider(420, 420, 30, 365, "Immunity Duration (days)", con.WIDTH, font, is_int=True),
    Slider(470, 420, 1, 365, "Duration (days)", con.WIDTH, font, is_int=True),

    Slider(520, 420, 1_000_000, 1_000_000_000_000,"Budget (£)",con.WIDTH,font, is_int=True)
]

running = True
clock =  pg.time.Clock()
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        for slider in sliders:
            slider.handle_event(event)

    setParameterScreen.fill((245, 245, 245))

    for slider in sliders:
        slider.draw(setParameterScreen)

    pg.display.flip()
    clock.tick(60)

pg.quit()




pg.quit()
sys.exit()


