


class Button:
    def __ init __ (self, txt, x_pos, y_pos, pWidth, pHeight, screen, colour):
        self.text = txt #text in button
        self.x_pos = x_pos #x co-ord of button
        self.y_pos = y_pos #y co-ord of button
        self.width = pWidth #width of button
        self.height = pHeight #height of button
        self.screen = screen #which surface to render the button on
        self.base_colour = colour # Store original color
        self.current_colour = colour # Current display color
        self.button = pg.Rect(x_pos, y_pos, pWidth, pHeight) #create a rectangular button
        self.is_hovered = False #boolean flag to see if the button is being hovered over
        self.is_clicked = False #boolean flag to see if the button is being clicked
        self.click_timer = 0 #click delays
        self.font = FONT #font of text of button



