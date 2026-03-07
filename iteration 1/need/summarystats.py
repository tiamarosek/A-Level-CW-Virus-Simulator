import constants as con
from databasetest import get_intervention_start


def display_stats(simulation_id,timesteps, infected, dead, recovered,screen ):
    """display summary statistics """

    #peak infected
    for i in range(1, len(infected) - 1): #iterate through no. of infected
        #find most no. of infected agents
        if infected[i] > infected[i - 1] and infected[i] > infected[i + 1]:
            peak_time = timesteps[i]
            peak_value = infected[i]

          #  print("infect Turning point at:", peak_time)
          #  print("Infected:", peak_value)

    growth_rates = []
    #Infection growth rate
    for i in range(1, len(infected)):
        if infected[i - 1] > 0:
            growth = (infected[i] - infected[i - 1]) / infected[i - 1]
            growth_rates.append(growth)
   # print("growth rates:", growth_rates)
    max_growth = max(growth_rates)
   # print("Max growth rate:", max_growth)

    #death rate
    print(dead[-1], (len(timesteps)//10))
    print("observed death rate:", (dead[-1]) / (len(timesteps)//10))
    intervention_start = get_intervention_start(simulation_id)[1]
    intervention_end = get_intervention_start(simulation_id)[2]
    before = growth_rates[:intervention_end]
    after = growth_rates[intervention_end:]

    avg_before = sum(before) / len(before)
    avg_after = sum(after) / len(after)

   # print("Avg growth before intervention:", avg_before)
   # print("Avg growth after intervention:", avg_after)

    stats = [
        f"Peak infected: {int(peak_value)}",
        f"Peak day: {int(peak_time)}",
        f"Total deaths: {int(dead[-1])}",
        f"observed death rate:{((dead[-1]) / (len(timesteps)/10)):.2f}",
        f"Total immune: {int(recovered[-1])}",
        f"Avg growth rate: {(sum(growth_rates) / len(growth_rates)):.2f}",
        f"Max growth rate: {max_growth:.2f}",
        f"Intervention effectiveness:{(avg_before - avg_after):.2f}%",
    ]

    y = 110
    for stat in stats:
        text_surface = con.FONT_SMALL.render(stat, True, con.WHITE)
        screen.blit(text_surface, (27, y))
        y += 30

