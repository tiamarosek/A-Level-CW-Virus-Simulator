
from sklearn.linear_model import LinearRegression
import numpy as np

#linear regression
# def linear_regression(timesteps, infected, horizon):
#     # Timesteps and infected data
#     X = timesteps
#     y = infected
#
#     # Calculate slope (m) and intercept (b) for y = m*x + b
#     n = len(X)
#     x_mean = sum(X)/n
#     y_mean = sum(y)/n
#
#     numerator = sum((X[i]-x_mean)*(y[i]-y_mean) for i in range(n))
#     denominator = sum((X[i]-x_mean)**2 for i in range(n))
#     m = numerator / denominator
#     b = y_mean - m * x_mean
#
#     # Predict future infections
#     future_day = timesteps[-1] + horizon
#     prediction = m * future_day + b
#
#     #print("Predicted infections in 5 days:", round(prediction))

def ar1_prediction(infected, horizon):
    """Simple AR(1) model to forecast infections"""

    # initialise variables used to estimate the AR(1) coefficient (phi)
    numerator = 0
    denominator = 0

    # iterate through infection data starting from the second value
    for t in range(1, len(infected)):
        # calculate numerator for phi estimation
        numerator += infected[t] * infected[t-1]
        # calculate denominator for phi estimation
        denominator += infected[t-1] ** 2

    # compute coefficient (phi)
    phi = numerator / denominator

    # use last infection value as starting point
    prediction = infected[-1]

    # forecast forward
    for _ in range(horizon):
        # each future value depends on the previous predicted value
        prediction = phi * prediction

    #debugging
    return round(prediction)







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