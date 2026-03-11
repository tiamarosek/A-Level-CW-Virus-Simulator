import matplotlib.pyplot as plt
import numpy as np
from databasetest import get_simulation_results, get_intervention_start
from matplotlib.backends.backend_agg import FigureCanvasAgg
import pygame as pg
from ml import ar1_prediction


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

def create_graph_surface(simulation_id,timesteps, infected, dead, recovered, displaying,horizon=4):
    """turn graph into pygame surface"""

    #create graph container (img and axes)
    fig, ax = plt.subplots(figsize=(5.5,3.7))
    # label axis
    ax.set_xlabel("Day")
    ax.set_ylabel("Population")

    if displaying == 'infected':
        #plot data
        ax.plot(timesteps, infected, label="Infected")
        # title
        ax.set_title("Infection Curve")
    elif displaying == 'deaths':
        predictions = ar1_prediction(infected, horizon)
        future_days = [timesteps[-1] + i + 1 for i in range(horizon)]
        # plot data
        ax.plot(future_days, predictions, linestyle="--", label="Dead")
        # title
        ax.set_title("Death Curve")
        # #assign value to total deaths
        # max_val = max(dead)
        # #If 0 restrict the y axis
        # if max_val == 0:
        #     ax.set_ylim(0, 1)
        # else:
        #     #set y axis 1 above total deaths
        #     ax.set_ylim(0, max_val + 1)



    elif displaying == 'all':

        # plot each line against timestep
        ax.plot(timesteps, infected, label="Infected")
        ax.plot(timesteps, dead, label="Deaths")
        ax.plot(timesteps, recovered, label="Recovered")

        # label graph and axis
        ax.set_xlabel("Timestep")
        ax.set_ylabel("Number of Agents")
        ax.set_title("Virus Simulation Results")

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
    #scale x axis to length of simulation
    ax.set_xlim(min(timesteps), max(timesteps))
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
    #save as pdf
    #fig.savefig("simulation_results.pdf")
    #Closing it frees memory.
    plt.close(fig)
    #Return the surface
    return surface


def save_graph_pdf(simulation_id, timesteps, infected, dead, recovered):
    """Save simulation graph as PDF"""

    fig, ax = plt.subplots(figsize=(5.5,3.7))

    ax.plot(timesteps, infected, label="Infected")
    ax.plot(timesteps, dead, label="Deaths")
    ax.plot(timesteps, recovered, label="Recovered")

    ax.set_xlabel("Day")
    ax.set_ylabel("Population")
    ax.set_title("Virus Simulation Results")

    ax.legend()
    ax.grid()

    fig.savefig(f"simulation_{simulation_id}.pdf")

    plt.close(fig)