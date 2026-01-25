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
        self.pos = pos  # Position (x, y) of slider center
        self.size = size  # Size (width, height) of slider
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
        
        # Container rectangle for the slider track
        self.container_rect = pg.Rect(
            self.slider_left_pos,
            self.slider_top_pos,
            self.size[0],
            self.size[1]
        )

        # Button rectangle for the draggable slider handle
        self.button_rect = pg.Rect(
            button_x - 8,  # Offset for centering
            self.slider_top_pos - 5,
            16,
            self.size[1] + 10
        )
        
        self.dragging = False  # Track if slider is being dragged
        self.value = self.get_value()  # Current slider value

    def render(self, screen):
        """Render the slider and its components to the screen"""
        # Draw container (track) - REMOVED light blue fill
        pg.draw.rect(screen, "darkgray", self.container_rect)
        pg.draw.rect(screen, "black", self.container_rect, 2,8)
        
        # Draw button (handle)
        pg.draw.rect(screen, con.DARK_GREEN, self.button_rect)
        pg.draw.rect(screen, con.BLACK, self.button_rect, 2)

    def move_slider(self, mouse_pos):
        """Update slider position based on mouse movement"""
        if self.dragging:
            # Clamp button position within slider bounds
            new_x = max(self.slider_left_pos, min(mouse_pos[0], self.slider_right_pos))
            self.button_rect.centerx = new_x
            self.value = self.get_value()

    def get_value(self) -> float:
        """Calculate current slider value based on handle position"""
        # Calculate value based on button position from left
        relative_pos = (self.button_rect.centerx - self.slider_left_pos) / self.size[0]
        value = self.min + (self.max - self.min) * relative_pos
        return round(value, 2)  # Round to 2 decimal places

    def set_value(self, value: float):
        """Set slider to a specific value"""
        # Set slider position based on value
        relative_pos = (value - self.min) / (self.max - self.min)
        new_x = self.slider_left_pos + (self.size[0] * relative_pos)
        self.button_rect.centerx = max(self.slider_left_pos, min(new_x, self.slider_right_pos))
        self.value = value

    def handle_event(self, event):
        """Handle mouse events for the slider"""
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
        """Return slider state for saving"""
        return {
            'name': self.name,
            'value': self.get_value()
        }

    def load_state(self, saved_state: dict):
        """Load slider state from saved data"""
        if saved_state['name'] == self.name:
            self.set_value(saved_state['value'])


class App:
    def __init__(self):
        self.screen = setParameterScreen
        
        # Center the sliders horizontally
        slider_x_start = con.WIDTH // 2 - 150  # Center slider group (300px width / 2)
        slider_spacing = 45  # Space between sliders
        
        # Original 5 sliders + 3 new sliders = 8 total
        self.sliders = [
            # Original sliders
            Slider((slider_x_start, 100), (300, 20), 0.0, 0, 100, "p1"),
            Slider((slider_x_start, 100 + slider_spacing), (300, 20), 0.0, 0, 100, " p2"),
            Slider((slider_x_start, 100 + slider_spacing*2), (300, 20), 0.0, 0, 100, "p3"),
            Slider((slider_x_start, 100 + slider_spacing*3), (300, 20), 0.0, 0, 100, "p4"),
            Slider((slider_x_start, 100 + slider_spacing*4), (300, 20), 0.0, 0, 100, "p5"),
            
            # New additional sliders
            Slider((slider_x_start, 100 + slider_spacing*5), (300, 20), 0.0, 0, 100, "p6"),
            Slider((slider_x_start, 100 + slider_spacing*6), (300, 20), 0.0, 0, 100, "p7"),
            Slider((slider_x_start, 100 + slider_spacing*7), (300, 20), 0.0, 0, 100, "p8 ")
        ]
        
        # Load saved values if they exist
        self.load_slider_values()
        
        # Save button
        self.save_button = pg.Rect(con.WIDTH - 280, con.HEIGHT - 80, 120, 40)
        self.save_message = ""
        self.save_message_timer = 0
        
        # Reset button
        self.reset_button = pg.Rect(con.WIDTH - 430, con.HEIGHT - 80, 120, 40)
        
        # Back button (bottom left)
        self.back_button = pg.Rect(20, con.HEIGHT - 80, 120, 40)
        
        # Next button (bottom right) - starts disabled
        self.next_button = pg.Rect(con.WIDTH - 140, con.HEIGHT - 80, 120, 40)
        self.next_button_enabled = False  # Track if Next button is enabled
        
        # Track if save has been clicked at least once
        self.has_saved = False
        
        self.running = True
        
    def render(self):
        """Render all elements to the screen"""
        # Background
        self.screen.fill((con.BG if hasattr(con, 'BG') else (240, 240, 240)))
        
        # Draw title
        font = pg.font.Font(None, 48)
        title_text = font.render("Historic Virus Parameters", True, (0, 0, 100))
        self.screen.blit(title_text, (con.WIDTH//2 - title_text.get_width()//2, 20))
        
        # Draw sliders
        for slider in self.sliders:
            slider.render(self.screen)
            
        # Draw labels ABOVE each slider
        label_font = pg.font.Font(None, 10)
        for i, slider in enumerate(self.sliders):
            # Draw slider name label above slider
            label_text = label_font.render(f"{slider.name}:", True, (0, 0, 0))
            label_x = slider.slider_left_pos + (slider.size[0] // 2) - (label_text.get_width() // 2)
            label_y = slider.pos[1] - 35  # Position above slider
            self.screen.blit(label_text, (label_x, label_y))
            
        # Display current values BELOW each slider
        value_font = pg.font.Font(None, 36)
        for i, slider in enumerate(self.sliders):
            value_text = f"{slider.value:.1f}"
            text_surface = value_font.render(value_text, True, (0, 0, 0))
            value_x = slider.slider_left_pos + (slider.size[0] // 2) - (text_surface.get_width() // 2) +20
            value_y = slider.pos[1] # Position below slider
            self.screen.blit(text_surface, (value_x, value_y))
            
            # Draw min and max labels at ends of slider
            min_font = pg.font.Font(None, 24)
            min_text = min_font.render(str(slider.min), True, (100, 100, 100))
            max_text = min_font.render(str(slider.max), True, (100, 100, 100))
            self.screen.blit(min_text, (slider.slider_left_pos - 15, slider.pos[1] - 5))
            self.screen.blit(max_text, (slider.slider_right_pos - 15, slider.pos[1] - 5))
        
        # Draw save button
        save_color = (50, 150, 50) if not self.has_saved else (100, 200, 100)
        pg.draw.rect(self.screen, save_color, self.save_button)
        pg.draw.rect(self.screen, (30, 100, 30), self.save_button, 3)
        save_font = pg.font.Font(None, 32)
        save_text = save_font.render("Save", True, (255, 255, 255))
        self.screen.blit(save_text, (self.save_button.x + 40, self.save_button.y + 10))
        
        # Draw reset button
        pg.draw.rect(self.screen, (200, 100, 50), self.reset_button)
        pg.draw.rect(self.screen, (150, 70, 30), self.reset_button, 3)
        reset_text = save_font.render("Reset", True, (255, 255, 255))
        self.screen.blit(reset_text, (self.reset_button.x + 30, self.reset_button.y + 10))
        
        # Draw back button (bottom left)
        pg.draw.rect(self.screen, (100, 100, 200), self.back_button)
        pg.draw.rect(self.screen, (70, 70, 150), self.back_button, 3)
        back_text = save_font.render("Back", True, (255, 255, 255))
        self.screen.blit(back_text, (self.back_button.x + 35, self.back_button.y + 10))
        
        # Draw next button (bottom right) - grayed out if not enabled
        if self.next_button_enabled:
            next_color = (100, 200, 100)  # Green when enabled
            border_color = (70, 150, 70)
            text_color = (255, 255, 255)
        else:
            next_color = (150, 150, 150)  # Gray when disabled
            border_color = (100, 100, 100)
            text_color = (200, 200, 200)
            
        pg.draw.rect(self.screen, next_color, self.next_button)
        pg.draw.rect(self.screen, border_color, self.next_button, 3)
        next_text = save_font.render("Next", True, text_color)
        self.screen.blit(next_text, (self.next_button.x + 35, self.next_button.y + 10))
        
        # Draw save message if active
        if self.save_message:
            msg_font = pg.font.Font(None, 28)
            msg_color = (50, 150, 50) if "success" in self.save_message.lower() else (200, 50, 50)
            msg_text = msg_font.render(self.save_message, True, msg_color)
            self.screen.blit(msg_text, (con.WIDTH//2 - msg_text.get_width()//2, con.HEIGHT - 130))
            
        # Draw instruction text if save hasn't been clicked
        if not self.has_saved:
            instruction_font = pg.font.Font(None, 24)
            instruction_text = instruction_font.render("Click 'Save' to enable the Next button", True, (150, 50, 50))
            self.screen.blit(instruction_text, (con.WIDTH//2 - instruction_text.get_width()//2, con.HEIGHT - 160))
        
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
            self.has_saved = True  # User has saved at least once
            self.next_button_enabled = True  # Enable the Next button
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
                # Note: Loading doesn't count as saving, so Next button stays disabled
        except Exception as e:
            print(f"Error loading slider values: {e}")
    
    def reset_sliders(self):
        """Reset all sliders to their initial values (left position)"""
        for slider in self.sliders:
            slider.set_value(slider.min)  # Set to minimum value (left)
        self.save_message = "Sliders reset to minimum values"
        self.save_message_timer = pg.time.get_ticks()
        # Resetting doesn't enable Next button - user still needs to save
    
    def handle_events(self):
        """Handle all pygame events"""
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
                elif self.back_button.collidepoint(event.pos):
                    print("Back button clicked - returning to main menu")
                    # Add your back navigation logic here
                elif self.next_button.collidepoint(event.pos) and self.next_button_enabled:
                    print("Next button clicked - proceeding to next screen")
                    # Add your next screen logic here
                elif self.next_button.collidepoint(event.pos) and not self.next_button_enabled:
                    # User clicked Next but it's disabled - show message
                    self.save_message = "Please save your settings first!"
                    self.save_message_timer = pg.time.get_ticks()
        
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
