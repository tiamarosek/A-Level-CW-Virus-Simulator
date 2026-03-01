import constants as con
import pygame as pg
#from mainprogramme import count_agent_states

STATE_COLOURS = {
    "susceptible": con.BLUE,      # Blue
    "infected": con.RED,         # Red
    "immune": con.GREEN,        # Green
    "dead": con.BLACK,               # Black
}

def draw_key(screen, agentArr):
    """draw live key for agents"""
    font = con.FONT_MEDIUM
    counts = count_agent_states(agentArr)
    x = 10
    y = 10
    spacing = 30

    for i, (state, colour) in enumerate(STATE_COLOURS.items()):
        text = f"{state.capitalize()}: {counts.get(state, 0)}"
        pg.draw.rect(screen, colour, (x, y + i * spacing, 20, 20))
        label = font.render(text, True, con.WHITE)
        screen.blit(label, (x + 30, y + i * spacing))