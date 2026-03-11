from ml import ar1_prediction
import matplotlib.pyplot as plt
from matplotlib.backends.backend_agg import FigureCanvasAgg

infected = [2,5,4,8,9,3,4,6,5,4,3,4,7]
horizon = 10

# generate predictions
predictions = ar1_prediction(infected, horizon)

# existing timesteps
timesteps = list(range(len(infected)))

# future timesteps
future_days = [timesteps[-1] + i + 1 for i in range(horizon)]

# plot real data
plt.plot(timesteps, infected, label="Observed infections")

# plot predictions
plt.plot(future_days, predictions, linestyle="--", marker="o", label="AR(1) forecast")
plt.axvline(timesteps[-1], linestyle=":", label="Forecast start")
# label graph
plt.xlabel("Day")
plt.ylabel("Infections")
plt.title("AR(1) Infection Forecast")

plt.legend()
plt.grid()

plt.show()