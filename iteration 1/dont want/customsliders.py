import pygame as pg
import constants as con
import sys

pg.init()

setParameterScreen = pg.display.set_mode((con.WIDTH, con.HEIGHT))
pg.display.set_caption('Historic Virus')

class Slider:
    def __init__(self, pos: tuple, size: tuple, initial_val: int, min_val: int, max_val: int, label: str):
        self.pos = pos
        self.size = size
        
        # Calculate track rectangle
        self.left_pos = pos[0] - (size[0] // 2)
        self.right_pos = pos[0] + (size[0] // 2)
        self.top_pos = pos[1] - (size[1] // 2)
        
        self.min_val = min_val
        self.max_val = max_val
        self.label = label
        
        # Calculate initial slider position based on initial value
        percentage = (initial_val - min_val) / (max_val - min_val)
        self.slider_x = self.left_pos + (percentage * size[0])
        
        # Create rectangles for track and slider button
        self.track_rect = pg.Rect(self.left_pos, self.top_pos, size[0], size[1])
        self.slider_radius = 15
        self.slider_rect = pg.Rect(
            self.slider_x - self.slider_radius,
            self.top_pos - self.slider_radius + size[1] // 2,
            self.slider_radius * 2,
            self.slider_radius * 2
        )
        
        self.font = pg.font.SysFont('arial', 22)
        self.dragging = False
        self.current_value = initial_val
    
    def handle_event(self, event):
        if event.type == pg.MOUSEBUTTONDOWN:
            if self.slider_rect.collidepoint(event.pos):
                self.dragging = True
        
        elif event.type == pg.MOUSEBUTTONUP:
            self.dragging = False
        
        elif event.type == pg.MOUSEMOTION and self.dragging:
            # Update slider position based on mouse
            mouse_x = max(self.track_rect.left, min(event.pos[0], self.track_rect.right))
            self.slider_x = mouse_x
            self.slider_rect.centerx = mouse_x
            
            # Calculate current value
            percentage = (mouse_x - self.track_rect.left) / self.track_rect.width
            self.current_value = self.min_val + (percentage * (self.max_val - self.min_val))
    
    def render(self, screen):
        # Draw slider track
        pg.draw.rect(screen, con.DARK_GREEN, self.track_rect, border_radius=5)
        pg.draw.rect(screen, con.BLACK, self.track_rect, 2, border_radius=5)
        
        # Draw slider button
        pg.draw.circle(screen, con.BLUE, (int(self.slider_x), self.pos[1]), self.slider_radius)
        pg.draw.circle(screen, con.BLACK, (int(self.slider_x), self.pos[1]), self.slider_radius, 2)
        
        # Draw label and value
        label_text = f"{self.label}: {self.current_value:.0f}"
        text_surface = self.font.render(label_text, True, con.BLACK)
        text_x = self.pos[0] - text_surface.get_width() // 2
        screen.blit(text_surface, (text_x, self.top_pos - 40))
        
        # Draw min and max labels
        min_text = self.font.render(str(self.min_val), True, con.BLACK)
        max_text = self.font.render(str(self.max_val), True, con.BLACK)
        screen.blit(min_text, (self.track_rect.left - 10, self.top_pos + 15))
        screen.blit(max_text, (self.track_rect.right - 10, self.top_pos + 15))

# Check if X_center exists in constants, otherwise calculate it
if hasattr(con, 'X_center'):
    X_center = con.X_center
else:
    X_center = con.WIDTH // 2

# Create sliders
sliders = [
    Slider((X_center, 150), (300, 10), 0, 0, 100, 'Infection Rate'),
    Slider((X_center, 250), (300, 10), 0, 0, 100, 'Mortality Rate'),
    Slider((X_center, 350), (300, 10), 0, 0, 100, 'Transmission Speed'),
    Slider((X_center, 450), (300, 10), 0, 0, 100, 'Incubation Days'),
    Slider((X_center, 550), (300, 10), 0, 0, 100, 'Contagious Period'),
    Slider((X_center, 650), (300, 10), 0, 0, 100, 'Severity Level'),
    Slider((X_center, 750), (300, 10), 0, 0, 100, 'Mutation Rate')
]

# Back button class
class Button:
    def __init__(self, text, x, y, width, height, color):
        self.text = text
        self.rect = pg.Rect(x, y, width, height)
        self.color = color
        self.font = pg.font.SysFont('arial', 28)
        self.hovered = False
    
    def draw(self, screen):
        # Check hover state
        mouse_pos = pg.mouse.get_pos()
        self.hovered = self.rect.collidepoint(mouse_pos)
        
        # Draw button with hover effect
        button_color = con.BLUE if self.hovered else self.color
        pg.draw.rect(screen, button_color, self.rect, border_radius=10)
        pg.draw.rect(screen, con.BLACK, self.rect, 2, border_radius=10)
        
        # Draw text
        text_surf = self.font.render(self.text, True, con.WHITE)
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)
    
    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

# Create back button
back_button = Button("Back to Menu", X_center - 100, 700, 200, 50, con.DARK_GREEN)

# Fonts for titles
font_large = pg.font.SysFont('arial', 48, bold=True)
font_medium = pg.font.SysFont('arial', 28)

running = True
clock = pg.time.Clock()

while running:
    # Handle events
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        
        # Handle slider events
        for slider in sliders:
            slider.handle_event(event)
        
        # Handle back button click
        if event.type == pg.MOUSEBUTTONDOWN:
            if back_button.is_clicked(event.pos):
                print("Returning to main menu...")
                running = False  # Or implement screen switching here
    
    # Fill background
    setParameterScreen.fill(con.BG)
    
    # Draw title
    title = font_large.render("VIRUS PARAMETERS", True, con.BLUE)
    title_x = X_center - title.get_width() // 2
    setParameterScreen.blit(title, (title_x, 30))
    
    # Draw subtitle
    subtitle = font_medium.render("Adjust sliders to configure virus properties", True, con.BLACK)
    subtitle_x = X_center - subtitle.get_width() // 2
    setParameterScreen.blit(subtitle, (subtitle_x, 90))
    
    # Draw all sliders
    for slider in sliders:
        slider.render(setParameterScreen)
    
    # Draw back button
    back_button.draw(setParameterScreen)
    
    # Draw instructions
    instructions = [
        "Drag the blue circles to adjust values",
        "Click 'Back to Menu' to return"
    ]
    
    for i, instruction in enumerate(instructions):
        instr_text = pg.font.SysFont('arial', 18).render(instruction, True, con.BLACK)
        instr_x = X_center - instr_text.get_width() // 2
        setParameterScreen.blit(instr_text, (instr_x, 770 + i * 25))
    
    # Update display
    pg.display.update()
    clock.tick(60)

pg.quit()
sys.exit()