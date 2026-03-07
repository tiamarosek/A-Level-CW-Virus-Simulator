import matplotlib.pyplot as plt
import numpy as np
from databasetest import get_simulation_results, get_intervention_start
from matplotlib.backends.backend_agg import FigureCanvasAgg
import pygame as pg


def plot_infection_over_time(simulation_id):
    """plot infection data"""

    simulation_results = get_simulation_results(simulation_id) #return tuple of results
    # access data using indexes
    timesteps = [row[0] for row in simulation_results]
    infected = [row[1] for row in simulation_results]
    deaths = [row[2] for row in simulation_results]
    recovered = [row[3] for row in simulation_results]
    #access matplotlib
    import matplotlib.pyplot as plt

    #plot each line against timestep
    plt.plot(timesteps, infected, label="Infected")
    plt.plot(timesteps, deaths, label="Deaths")
    plt.plot(timesteps, recovered, label="Recovered")

    #label graph and axis
    plt.xlabel("Timestep")
    plt.ylabel("Number of Agents")
    plt.title("Virus Simulation Results")

    #show key
    plt.legend()
    plt.grid()

    #show graph
    plt.show()

#plot_infection_over_time(33)

def create_graph_surface(simulation_id,timesteps, infected, dead, recovered, displaying):
    """turn graph into pygame surface"""

    #create graph container (img and axes)
    fig, ax = plt.subplots(figsize=(5.5,3.7))
    # label axis
    ax.set_xlabel("Day")
    ax.set_ylabel("Population")

    if displaying == 'infected':
        # for i in range(1, len(infected) - 1): #iterate through no. of infected
        #         #find most no. of infected agents
        #     if infected[i] > infected[i - 1] and infected[i] > infected[i + 1]:
        #         peak_time = timesteps[i]
        #         peak_value = infected[i]
        #
        #         print("Turning point at:", peak_time)
        #         print("Infected:", peak_value)

        #plot data
        ax.plot(timesteps, infected, label="Infected")
        # title
        ax.set_title("Infection Curve")
    elif displaying == 'deaths':
        # plot data
        ax.plot(timesteps, dead, label="Dead")
        # title
        ax.set_title("Death Curve")
    elif displaying == 'all':

        # plot each line against timestep
        plt.plot(timesteps, infected, label="Infected")
        plt.plot(timesteps, dead, label="Deaths")
        plt.plot(timesteps, recovered, label="Recovered")

        # label graph and axis
        plt.xlabel("Timestep")
        plt.ylabel("Number of Agents")
        plt.title("Virus Simulation Results")

        # title
        ax.set_title("Virus Simulation Results")

    intervention_time = get_intervention_start(simulation_id)[1]

    if intervention_time:
        ax.axvline(intervention_time, linestyle="--", label="Intervention Start")

        ax.annotate(
            "Intervention begins",
            (intervention_time, max(infected) * 0.8),
            xytext=(intervention_time + 10, max(infected) * 0.9),
            arrowprops=dict(arrowstyle="->")
        )

    #plot key
    ax.legend()
    #add gridlines
    ax.grid()
    #render graph onto canvas background to be exported
    canvas = FigureCanvasAgg(fig)
    canvas.draw()
    renderer = canvas.get_renderer()
    #graph pixel data
    raw_data = renderer.buffer_rgba()
    #Pygame needs to know how big the image is.
    size = canvas.get_width_height()
    #Convert to a Pygame surface
    surface = pg.image.frombuffer(raw_data, size, "RGBA")
    #Closing it frees memory.
    plt.close(fig)
    #Return the surface
    return surface