import pygame as pg
import constants as con
import sys

pg.init()

setParameterScreen = pg.display.set_mode((con.WIDTH, con.HEIGHT))
pg.display.set_caption('Historic Virus')


class Slider:
    def __init__(self, pos, size, min_val, max_val, initial_val, label):
        self.pos = pos
        self.size = size
        self.min = min_val
        self.max = max_val
        self.label = label

        self.left = pos[0] - size[0] // 2
        self.top = pos[1] - size[1] // 2

        self.bar = pg.Rect(self.left, self.top, size[0], size[1])

        ratio = (initial_val - self.min) / (self.max - self.min)
        self.slider_x = self.left + ratio * size[0]

        self.knob = pg.Rect(0, self.top - 5, 10, size[1] + 10)
        self.knob.centerx = self.slider_x

        self.font = pg.font.SysFont("arial", 20)
        self.dragging = False

    def handle_event(self, event):
        if event.type == pg.MOUSEBUTTONDOWN:
            if self.knob.collidepoint(event.pos):
                self.dragging = True

        elif event.type == pg.MOUSEBUTTONUP:
            self.dragging = False

        elif event.type == pg.MOUSEMOTION and self.dragging:
            x = max(self.left, min(event.pos[0], self.left + self.size[0]))
            self.knob.centerx = x

    def get_value(self):
        ratio = (self.knob.centerx - self.left) / self.size[0]
        return round(self.min + ratio * (self.max - self.min), 2)

    def render(self, screen):
        pg.draw.rect(screen, con.DARK_GREEN, self.bar, border_radius=10)
        pg.draw.rect(screen, con.BLACK, self.bar, 2, border_radius=10)
        pg.draw.rect(screen, con.BLUE, self.knob)

        text = self.font.render(f"{self.label}: {self.get_value()}", True, con.BLACK)
        screen.blit(text, (self.left, self.top - 30))
            

        
        
sliders = [
    Slider((con.X_center, 150), (300,10), 30, 100,100, 'p1'),
    Slider((con.X_center, 250), (300,10), 0, 0,100, 'p2'),
    Slider((con.X_center, 350), (300,10), 0, 0,100, 'p3'),
    Slider((con.X_center, 450), (300,10), 0, 0,100, 'p4'),
    Slider((con.X_center, 550), (300,10), 0, 0,100, 'p5'),
    Slider((con.X_center, 650), (300,10), 0, 0,100, 'p6'),
    Slider((con.X_center, 750), (300,10), 0, 0,100, 'p7')]

running = True
clock = pg.time.Clock()

while running:
    setParameterScreen.fill(con.WHITE)

    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        for slider in sliders:
            slider.handle_event(event)

    for slider in sliders:
        slider.render(setParameterScreen)

    pg.display.update()
    clock.tick(60)

pg.quit()
sys.exit()