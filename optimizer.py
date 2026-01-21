import numpy as np
from .model import predictcoeff as predict


def _gradient_descent(x, y, lr=0.1, epochs=1000):
    """
    Gradient descent to minimize MSE
    """
    w0 = 0.0
    w1 = 0.0
    N = len(x) 

    for _ in range(epochs):
        y_hat = predict(x, w0, w1)
        error = y - y_hat

        dw0 = (-2 / N) * np.sum(error)
        dw1 = (-2 / N) * np.sum(x * error)

        w0 -= lr * dw0
        w1 -= lr * dw1

    return w0, w1

def predictcoeff(x, y, lr=0.1, epochs=1000):
    """
    High-level API to compute calibration coefficients.
    """
    return _gradient_descent(x, y, lr, epochs)