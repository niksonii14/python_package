import numpy as np

def predictcoeff(x, w0, w1):
    """
    Linear calibration model:
    T = w0 + w1*x
    will use this for gradient descent solver
    """
    return w0 + w1*x


def mse(y, y_hat):
    
    #Mean Squared Error cost function
    return np.mean((y - y_hat) ** 2)
