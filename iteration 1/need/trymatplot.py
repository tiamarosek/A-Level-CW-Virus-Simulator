import matplotlib.pyplot as plt
import numpy as np
from databasetest import get_simulation_results

# x = np.linspace(0, 10, 5)
# y = np.sin(x)
# days = [1,2,3,4,5]
# infected = [3,8,21,45,60]
# plt.plot(days, infected, 'r:')
# plt.plot(x,y,'b--')
# plt.annotate('peak infectiion rate', xy=(2, 1), xytext=(3, 1.5),
#              arrowprops=dict(facecolor='black', shrink=0.05),
#              )
#
#
# plt.xlabel("day")
# plt.ylabel("no. of infected agents")
# plt.title('infections over time')
#
# plt.show()

def plot_infection_over_time(simulation_id):

    simulation_results = get_simulation_results(simulation_id)
    timesteps = [row[0] for row in simulation_results]
    infected = [row[1] for row in simulation_results]
    deaths = [row[2] for row in simulation_results]
    recovered = [row[3] for row in simulation_results]
    import matplotlib.pyplot as plt

    plt.plot(timesteps, infected, label="Infected")
    plt.plot(timesteps, deaths, label="Deaths")
    plt.plot(timesteps, recovered, label="Recovered")

    plt.xlabel("Timestep")
    plt.ylabel("Number of Agents")
    plt.title("Virus Simulation Results")

    plt.legend()
    plt.grid()

    plt.show()

plot_infection_over_time(33)