
from sklearn.linear_model import LinearRegression
import numpy as np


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
    #validation: ensure no zero error
    if denominator == 0:
        return [infected[-1]] * horizon
    phi = numerator / denominator

    # use last infection value as starting point
    prediction = infected[-1]
    predictionArr = []

    # forecast forward
    for _ in range(horizon):
        # each future value depends on the previous predicted value
        prediction = phi * prediction
        predictionArr.append(prediction)
    #debugging
    #return round(prediction)

    return predictionArr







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