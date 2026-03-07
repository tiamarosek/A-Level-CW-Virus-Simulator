
from sklearn.linear_model import LinearRegression
import numpy as np

#linear regression
def linear_regression(timesteps, infected, horizon):
    # Timesteps and infected data
    X = timesteps
    y = infected

    # Calculate slope (m) and intercept (b) for y = m*x + b
    n = len(X)
    x_mean = sum(X)/n
    y_mean = sum(y)/n

    numerator = sum((X[i]-x_mean)*(y[i]-y_mean) for i in range(n))
    denominator = sum((X[i]-x_mean)**2 for i in range(n))
    m = numerator / denominator
    b = y_mean - m * x_mean

    # Predict future infections
    future_day = timesteps[-1] + horizon
    prediction = m * future_day + b

    print("Predicted infections in 5 days:", round(prediction))









#
#
#
#
# #find anomalies:
# import numpy as np
#
# mean = np.mean(infected)
# std = np.std(infected)
#
# for i, val in enumerate(infected):
#     if val > mean + 2*std:
#         print("Spike on day", timesteps[i])