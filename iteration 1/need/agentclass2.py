import random
import math
import constants as con
import pygame as pg


#screen = pg.display.set_mode((con.WIDTH, con.HEIGHT))
#pg.display.set_caption('Virus Simulator')
#clock = pg.time.Clock()

class Agent:
    def __init__(
        self,
        id: int,
        state: str,
        #compliant: bool = True,
        x: float,
        y: float,
        infection_timer: int = 0,
        speed: float = 1.0,
        infection_radius: float = 15,
        infection_probability: float = 0.8,
        compliant: bool = True,
        immunity_timer: int = 0,
        death_rate: float = 0.5,
        ): # put death rate

        self.id = id#unique id of each agent
        self.state = state# e.g. "susceptible", "infected", "immune", "dead"
        #self.compliant = compliant#is agent compliant?
        self.x = x #xpos of agent
        self.y = y #ypos of agent
        self.infection_timer = infection_timer #track time since infection
        self.speed = speed#speed of agent
        self.infection_radius = infection_radius #infection proximity range
        self.radius = 4 #radius of agent
        angle = random.uniform(0, 2 * math.pi) #angle of movement
        self.vx = math.cos(angle)*self.speed #velocity in x direction
        self.vy = math.sin(angle)*self.speed #velocity in y direction
        self.infection_probability = infection_probability
        self.compliant = compliant
        self.immunity_timer = immunity_timer
        self.death_rate = death_rate
    # -------------------- METHODS --------------------

    def move(self, sim_left: int, sim_top: int, sim_right: int, sim_bottom: int):
        """Random movement unless dead."""
        if self.state == "dead":
            return

        # small random changes, not full reset
        self.vx += random.uniform(-0.2, 0.2)
        self.vy += random.uniform(-0.2, 0.2)

        # normalise speed
        mag = math.hypot(self.vx, self.vy)
        if mag != 0:
            self.vx = (self.vx / mag) * self.speed
            self.vy = (self.vy / mag) * self.speed

        self.x += self.vx
        self.y += self.vy

        #Keep agent within simulation space
       # self.x = max(0, min(width, self.x))
       # self.y = max(0, min(height, self.y))
        
        #-------boundary handling --------
        #
        # #left wall
        # if self.x - self.radius < 0:
        #     self.x = self.radius
        #     self.vx *= -1  # reflect horizontally
        #
        #     # Right wall
        # elif self.x + self.radius > width:
        #     self.x = width - self.radius
        #     self.vx *= -1
        #
        #     # Top wall
        # if self.y - self.radius < 0:
        #     self.y = self.radius
        #     self.vy *= -1  # reflect vertically
        #
        #     # Bottom wall
        # elif self.y + self.radius > height:
        #     self.y = height - self.radius
        #     self.vy *= -1

        # left boundary
        if self.x - self.radius < sim_left:
            self.x = sim_left + self.radius
            self.vx *= -1
        # right boundary
        elif self.x + self.radius > sim_right:
            self.x = sim_right - self.radius
            self.vx *= -1
        # top boundary
        if self.y - self.radius < sim_top:
            self.y = sim_top + self.radius
            self.vy *= -1
        # bottom boundary
        elif self.y + self.radius > sim_bottom:
            self.y = sim_bottom - self.radius
            self.vy *= -1




    def update_state(self):
        """update infection timer, handle recovery"""
        #------infected------------
        if self.state == "infected":
            self.infection_timer += 1
            self.speed = 0.5 #change all stay slow

            #recover after fixed period
            if self.infection_timer > 2000:
                if random.random() < self.death_rate:
                    self.state = "dead"
                else:
                    self.state = 'immune'

        #------immune----------
        if self.state == "immune":
            self.immunity_timer +=1

            #mutation
            if self.immunity_timer > 2000:
                self.state = 'susceptible'

        #-------susceptible--------
        if self.state == "susceptible":
            self.speed = 1

        #---------dead-------------
        if self.state == "dead":
            self.speed = 0



    def draw(self,screen):
        """draw agent"""
        #control colour based on state
        if self.state == "infected":
            colour = con.RED
        elif self.state == "immune":
            colour = con.GREEN
        elif self.state == "dead":
            colour = con.BLACK
        elif self.state == "susceptible":
            colour = con.BLUE
        #render agent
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

    def check_proximity(self,other_agent):
        xdist = abs(self.x - other_agent.x) #find x distance between 2 agents
        ydist = abs(self.y - other_agent.y) #find y distance between 2 agents
        distance = math.sqrt(xdist**2 + ydist**2) #calculate magnitude of distance
        return distance

    def infect(self,other_agent):
        if self.state != "infected": #agent must be infected to infect
            return
        if other_agent.state != "susceptible": #agent must be susceptible to be infected
            return

        if self.check_proximity(other_agent) <= self.infection_radius: #if distance within infection radius
            if random.random() < self.infection_probability: #generate randum number
                other_agent.state = "infected" #infect susceptible agent
                other_agent.update_state()#update agent state


#-----------initialise population func--------

def initialise_population(
        population_size: int,
        initial_infected: int,
        x_min,
        y_min,
        x_max,
        y_max
):
    """
    Creates a list of Agent objects,
    randomly placed on the screen,
    with a fixed number initially infected.
    """

    populationArr = []

    for i in range(population_size): #iterate through populationArr
        #  assign Random initial position to each agent
        x = random.uniform(x_min, x_max)
        y = random.uniform(y_min, y_max)

        agent = Agent(
            id=i,
            x=x,
            y=y,
            state= 'susceptible'
        )

        populationArr.append(agent)

    # Randomly select agents to be initially infected
    infected_agents = random.sample(populationArr, initial_infected)
    for agent in infected_agents:
        agent.state = "infected"
        agent.infection_timer = 0

    return populationArr
#
# agentArr =initialise_population(population_size=100,
#                                 initial_infected=20,
#                                 width=con.WIDTH, height=con.HEIGHT)


# running = True
# paused = False #pause flag
# while running:
#     for event in pg.event.get():
#         if event.type == pg.QUIT:
#             running = False
#
#         elif event.type == pg.KEYDOWN:
#             if event.key == pg.K_SPACE: #if space pressed
#                 paused = not paused#toggle pause
#
#             # Fill background
#     screen.fill(con.BG)
#     for agent in agentArr:
#         if not paused:#move and update agents only when not paused
#             agent.move(con.WIDTH,con.HEIGHT)
#             agent.update_state()
#         agent.draw(screen)#always draw agents
#
# #only run infection logic when simulation playing
#     if not paused:
#         for i,agent in enumerate(agentArr): #iterte through all agents using index
#             for other_agent in agentArr[i+1:]:#slice agent list, to avoid self infection
#                 agent.infect(other_agent)#attempt infect
#                 other_agent.infect(agent)
#
#     pg.display.update()
#     clock.tick(60)

#pg.quit()

