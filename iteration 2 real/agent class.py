import random
import math

class Agent:
    def __init__(
        self,
        id: int,
        state: str,
        compliant: bool,
        x: float,
        y: float,
        infection_timer: int = 0,
        immunity_timer: int = 0,
        speed: float = 1.0,
        maskWorn: bool = False,
        vaccineType: int = 0,
        hospitalised: bool = False,
        infection_radius: float = 5.0,
        hospital_timer: int = 0):

        self.id = id#unique id of each agent
        self.state = state# e.g. "susceptible", "infected", "immune", "dead"
        self.compliant = compliant#is agent compliant?
        self.x = x #xpos of agent
        self.y = y #ypos of agent
        self.infection_timer = infection_timer #track time since infection
        self.immunity_timer = immunity_timer#track time since immunity
        self.speed = speed#speed of agent
        self.maskWorn = maskWorn#is agent wearing a mask
        self.vaccineType = vaccineType#ennumerated vax status
        self.hospitalised = hospitalised#is agent hospitalised
        self.infection_radius = infection_radius#determine interaction range
        self.hospital_timer = hospital_timer #track duration of hospitalisation


    # -------------------- METHODS --------------------

    def move(self, width: int, height: int):
        """Random movement unless hospitalised or dead."""
        if self.state == "dead" or self.hospitalised:
            return

        angle = random.uniform(0, 2 * math.pi)
        self.x += math.cos(angle) * self.speed
        self.y += math.sin(angle) * self.speed

        # Keep agent within simulation space
        self.x = max(0, min(width, self.x))
        self.y = max(0, min(height, self.y))

    def infect(self, other):
        """Attempt to infect another agent."""
        #states must be infected and susceptible, otherwise cannot infect
        if self.state != "infected" or other.state != "susceptible":
            return

        #calc distance between 2 agents
        distance = math.dist((self.x, self.y), (other.x, other.y))
        if distance <= self.infection_radius:
            transmission_prob = 0.3
            #if masks worn reduce transmission probability
            if self.maskWorn:
                transmission_prob *= 0.5
            if other.maskWorn:
                transmission_prob *= 0.5
                #if vax reduce transmission probability
            if other.vaccineType > 0:
                transmission_prob *= 0.6
                #generate random val, for stochastic transmission
            if random.random() < transmission_prob:
                other.state = "infected"
                other.infection_timer = 0

    def becomeImmune(self):
        """Transition from infected to immune."""
        self.state = "immune"
        self.immunity_timer = 0
        self.infection_timer = 0

    def die(self):
        """Agent dies and stops interacting."""
        self.state = "dead"
        self.speed = 0
        self.hospitalised = False

    def update_state(self):
        """Update infection, immunity, and hospital status."""
        if self.state == "infected":
            self.infection_timer += 1#increment infection timer

            # infection thresholds ended, agent can recover
            if self.infection_timer > 200:
                self.becomeImmune()

                #chance of hospitalisation
            elif self.infection_timer > 100 and not self.hospitalised:
                if random.random() < 0.05:
                    self.hospitalise()
            #death probability
            elif random.random() < 0.001:
                self.die()

            #increment immunity timer
        elif self.state == "immune":
            self.immunity_timer += 1
            #immunity threshold reached
            if self.immunity_timer > 500:
                self.state = "susceptible"
                self.immunity_timer = 0

        # #hospital timer incremented
        # if self.hospitalised:
        #     self.hospital_timer += 1
        #     #no longer hospitalised once threshold reached
        #     if self.hospital_timer > 150:
        #         self.hospitalised = False
        #         self.hospital_timer = 0

    def apply_intervention(self, intervention: dict):
        """Apply policy interventions (e.g. masks, speed limits)."""
        if intervention.get("mask_mandate_active") and self.compliant:
            self.maskWorn = True

        if "speed_limit" in intervention:
            self.speed = min(self.speed, intervention["speed_limit"])

        if intervention.get("vaccination") and self.vaccineType == 0:
            self.vaccineType = intervention.get("vaccine_type", 1)

    def hospitalise(self):
        """Send agent to hospital."""
        self.hospitalised = True
        self.hospital_timer = 0
        self.speed = 0
