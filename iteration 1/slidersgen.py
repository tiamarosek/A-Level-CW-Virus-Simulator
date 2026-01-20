import constants as con
import sys
import pygame as pg
import json
import os

pg.init()

setParameterScreen = pg.display.set_mode((con.WIDTH, con.HEIGHT))
pg.display.set_caption('Historic Virus')

class Slider:
    def __init__(self, pos: tuple, size: tuple, initial_val: float, min_val: int, max_val: int, name: str): 
        self.pos = pos
        self.size = size
        self.name = name  # Name for saving/loading

        # Calculate positions based on left start
        self.slider_left_pos = self.pos[0]
        self.slider_right_pos = self.pos[0] + self.size[0]
        self.slider_top_pos = self.pos[1] - (self.size[1] // 2)
    
        self.min = min_val
        self.max = max_val
        
        # Calculate initial button position from left
        self.initial_val = initial_val
        button_x = self.slider_left_pos + (self.size[0] * initial_val)
        
        self.container_rect = pg.Rect(
            self.slider_left_pos,
            self.slider_top_pos,
            self.size[0],
            self.size[1]
        )

        self.button_rect = pg.Rect(
            button_x - 8,  # Offset for centering
            self.slider_top_pos - 5,
            16,
            self.size[1] + 10
        )
        
        self.dragging = False
        self.value = self.get_value()

    def render(self, screen):
        # Draw container
        pg.draw.rect(screen, "darkgray", self.container_rect)
        pg.draw.rect(screen, "black", self.container_rect, 2)
        
        # Draw filled portion (from left to button)
        filled_rect = pg.Rect(
            self.slider_left_pos,
            self.slider_top_pos,
            self.button_rect.centerx - self.slider_left_pos,
            self.size[1]
        )
        pg.draw.rect(screen, "lightblue", filled_rect)
        
        # Draw button
        pg.draw.rect(screen, "blue", self.button_rect)
        pg.draw.rect(screen, "darkblue", self.button_rect, 2)
        
        # Draw slider name
        font = pg.font.Font(None, 28)
        name_text = font.render(f"{self.name}:", True, (0, 0, 0))
        screen.blit(name_text, (self.slider_left_pos - 120, self.pos[1] - 10))

    def move_slider(self, mouse_pos):
        if self.dragging:
            # Clamp button position within slider bounds
            new_x = max(self.slider_left_pos, min(mouse_pos[0], self.slider_right_pos))
            self.button_rect.centerx = new_x
            self.value = self.get_value()

    def get_value(self) -> float:
        # Calculate value based on button position from left
        relative_pos = (self.button_rect.centerx - self.slider_left_pos) / self.size[0]
        value = self.min + (self.max - self.min) * relative_pos
        return round(value, 2)  # Round to 2 decimal places

    def set_value(self, value: float):
        # Set slider position based on value
        relative_pos = (value - self.min) / (self.max - self.min)
        new_x = self.slider_left_pos + (self.size[0] * relative_pos)
        self.button_rect.centerx = max(self.slider_left_pos, min(new_x, self.slider_right_pos))
        self.value = value

    def handle_event(self, event):
        if event.type == pg.MOUSEBUTTONDOWN:
            if self.button_rect.collidepoint(event.pos) or self.container_rect.collidepoint(event.pos):
                self.dragging = True
                self.move_slider(event.pos)  # Move immediately to click position
                return True
        elif event.type == pg.MOUSEBUTTONUP:
            self.dragging = False
        elif event.type == pg.MOUSEMOTION:
            if self.dragging:
                self.move_slider(event.pos)
                return True
        return False

    def save_state(self) -> dict:
        return {
            'name': self.name,
            'value': self.get_value()
        }

    def load_state(self, saved_state: dict):
        if saved_state['name'] == self.name:
            self.set_value(saved_state['value'])


class App:
    def __init__(self):
        self.screen = setParameterScreen
        self.sliders = [
            Slider((200, 100), (300, 20), 0.0, 0, 100, "Infection Rate"),  # Start from left (0.0)
            Slider((200, 150), (300, 20), 0.0, 0, 100, "Mortality Rate"),  # Start from left (0.0)
            Slider((200, 200), (300, 20), 0.0, 0, 100, "Recovery Rate"),   # Start from left (0.0)
            Slider((200, 250), (300, 20), 0.0, 0, 100, "Transmission"),    # Start from left (0.0)
            Slider((200, 300), (300, 20), 0.0, 0, 100, "Immunity")         # Start from left (0.0)
        ]
        
        # Load saved values if they exist
        self.load_slider_values()
        
        # Save button
        self.save_button = pg.Rect(con.WIDTH - 150, con.HEIGHT - 50, 120, 40)
        self.save_message = ""
        self.save_message_timer = 0
        
        # Reset button
        self.reset_button = pg.Rect(con.WIDTH - 300, con.HEIGHT - 50, 120, 40)
        
        self.running = True
        
    def render(self):
        # Background
        self.screen.fill((con.BG if hasattr(con, 'BG') else (240, 240, 240)))
        
        # Draw title
        font = pg.font.Font(None, 48)
        title_text = font.render("Historic Virus Parameters", True, (0, 0, 100))
        self.screen.blit(title_text, (con.WIDTH//2 - title_text.get_width()//2, 20))
        
        # Draw sliders
        for slider in self.sliders:
            slider.render(self.screen)
            
        # Display current values
        font = pg.font.Font(None, 36)
        for i, slider in enumerate(self.sliders):
            value_text = f"{slider.value:.1f}"
            text_surface = font.render(value_text, True, (0, 0, 0))
            self.screen.blit(text_surface, (slider.slider_right_pos + 20, slider.pos[1] - 10))
            
            # Draw min and max labels
            min_font = pg.font.Font(None, 24)
            min_text = min_font.render(str(slider.min), True, (100, 100, 100))
            max_text = min_font.render(str(slider.max), True, (100, 100, 100))
            self.screen.blit(min_text, (slider.slider_left_pos - 15, slider.pos[1] + 15))
            self.screen.blit(max_text, (slider.slider_right_pos - 15, slider.pos[1] + 15))
        
        # Draw save button
        pg.draw.rect(self.screen, (50, 150, 50), self.save_button)
        pg.draw.rect(self.screen, (30, 100, 30), self.save_button, 3)
        save_font = pg.font.Font(None, 32)
        save_text = save_font.render("Save Values", True, (255, 255, 255))
        self.screen.blit(save_text, (self.save_button.x + 10, self.save_button.y + 10))
        
        # Draw reset button
        pg.draw.rect(self.screen, (200, 100, 50), self.reset_button)
        pg.draw.rect(self.screen, (150, 70, 30), self.reset_button, 3)
        reset_text = save_font.render("Reset", True, (255, 255, 255))
        self.screen.blit(reset_text, (self.reset_button.x + 30, self.reset_button.y + 10))
        
        # Draw save message if active
        if self.save_message:
            msg_font = pg.font.Font(None, 28)
            msg_text = msg_font.render(self.save_message, True, (50, 150, 50))
            self.screen.blit(msg_text, (con.WIDTH//2 - msg_text.get_width()//2, con.HEIGHT - 100))
        
        pg.display.flip()
    
    def save_slider_values(self):
        """Save slider values to a JSON file"""
        saved_data = {
            'sliders': [slider.save_state() for slider in self.sliders],
            'timestamp': pg.time.get_ticks()
        }
        
        try:
            with open('slider_values.json', 'w') as f:
                json.dump(saved_data, f, indent=2)
            self.save_message = "Values saved successfully!"
            print("Slider values saved to slider_values.json")
        except Exception as e:
            self.save_message = f"Error saving: {str(e)}"
            print(f"Error saving slider values: {e}")
        
        self.save_message_timer = pg.time.get_ticks()
    
    def load_slider_values(self):
        """Load slider values from JSON file"""
        try:
            if os.path.exists('slider_values.json'):
                with open('slider_values.json', 'r') as f:
                    saved_data = json.load(f)
                
                for saved_slider in saved_data['sliders']:
                    for slider in self.sliders:
                        if slider.name == saved_slider['name']:
                            slider.load_state(saved_slider)
                
                print("Slider values loaded from slider_values.json")
                self.save_message = "Values loaded!"
                self.save_message_timer = pg.time.get_ticks()
        except Exception as e:
            print(f"Error loading slider values: {e}")
    
    def reset_sliders(self):
        """Reset all sliders to their initial values (left position)"""
        for slider in self.sliders:
            slider.set_value(slider.min)  # Set to minimum value (left)
        self.save_message = "Sliders reset to minimum values"
        self.save_message_timer = pg.time.get_ticks()
    
    def handle_events(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.running = False
                return False
            
            # Handle slider events
            for slider in self.sliders:
                slider.handle_event(event)
            
            # Handle button clicks
            if event.type == pg.MOUSEBUTTONDOWN:
                if self.save_button.collidepoint(event.pos):
                    self.save_slider_values()
                elif self.reset_button.collidepoint(event.pos):
                    self.reset_sliders()
        
        # Clear save message after 2 seconds
        if self.save_message and pg.time.get_ticks() - self.save_message_timer > 2000:
            self.save_message = ""
        
        return True

# Main execution
if __name__ == "__main__":
    app = App()
    clock = pg.time.Clock()
    
    while app.running:
        app.handle_events()
        app.render()
        clock.tick(60)

    pg.quit()
    sys.exit()