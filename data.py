import numpy as np

def generatedata(N=150):
    
    x = np.linspace(0, 1, N)

    # True temperature (true calibration model)
    true_temperature = 98.5 * x - 3.2

    # Gaussian noise
    noise = np.random.normal(0, 0.5, N)

    # noisy calibration measurements
    measured_temperature = true_temperature + noise

    return x, measured_temperature, true_temperature

def load_csv(filepath):
    """
    Load calibration data from a CSV file.
    Expected format: two columns -> x, y
    """
    data = np.loadtxt(filepath, delimiter=",")
    x = data[:, 0]
    y = data[:, 1]
    return x, y
