import random
import math
import constants as con
import pygame as pg

class Agent:
    def __init__(
        self,
        id: int,
        state: str,
        compliant: bool,
        x: float,
        y: float,
        infection_timer: int = 0,
        speed: float = 1.0,
        infection_radius: float = 5.0):

        self.id = id#unique id of each agent
        self.state = state# e.g. "susceptible", "infected", "immune", "dead"
        self.compliant = compliant#is agent compliant?
        self.x = x #xpos of agent
        self.y = y #ypos of agent
        self.infection_timer = infection_timer #track time since infection
        self.speed = speed#speed of agent
        self.infection_radius = infection_radius #infection proximity range
        self.radius = 4
    # -------------------- METHODS --------------------

    def move(self, width: int, height: int):
        """Random movement unless dead."""
        if self.state == "dead":
            return

        angle = random.uniform(0, 2 * math.pi)
        self.x += math.cos(angle) * self.speed
        self.y += math.sin(angle) * self.speed

        # Keep agent within simulation space
        self.x = max(0, min(width, self.x))
        self.y = max(0, min(height, self.y))

    def update_state(self):
        """update infection timer, handle recovery"""
        if self.state == "infected":
            self.infection_timer += 1

            #recover after fixed period
            if self.infection_timer > 200:
                self.state = "immune"

    def draw(self,screen):
        """draw agent"""

        if self.state == "infected":
            colour = con.RED
        elif self.state == "immune":
            colour = con.GREEN
        elif self.state == "dead":
            colour = con.BLACK
        elif self.state == "susceptible":
            colour = con.BLUE

        pg.draw.circle(screen, colour, (int(self.x), int(self.y)), self.radius)


    #-----set methods-------------------:

    def set_id(self,id):
        self.id = id
    def set_state(self,state):
        self.state = state
    def set_compliant(self,compliant):
        self.compliant = compliant
    def set_x(self,x):
        self.x = x
    def set_y(self,y):
        self.y = y


#-----------initialise population func--------

def initialise_population(
        population_size: int,
        initial_infected: int,
        width: int,
        height: int
):
    """
    Creates a list of Agent objects,
    randomly placed on the screen,
    with a fixed number initially infected.
    """

    populationArr = []

    for i in range(population_size): #iterate through populationArr
        #  assign Random initial position to each agent
        x = random.uniform(0, width)
        y = random.uniform(0, height)

        agent = Agent(
            id=i,
            x=x,
            y=y
        )

        populationArr.append(agent)

    # Randomly select agents to be initially infected
    infected_agents = random.sample(populationArr, initial_infected)
    for agent in infected_agents:
        agent.state = "infected"
        agent.infection_timer = 0

    return populationArr

