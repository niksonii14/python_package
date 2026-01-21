import matplotlib.pyplot as plt
from .model import predictcoeff, mse

def evaluate(x, y, true_y, w0, w1):
    y_hat = predictcoeff(x, w0, w1)

    error = mse(y, y_hat)
    print("Final MSE:", error)

    plt.figure(figsize=(10, 6))

    # Noisy measurements
    plt.scatter(
        x, y,
        label="Noisy measurements",
        color="blue",
        alpha=0.6,
        s=30
    )

    # True model
    plt.plot(
        x, true_y,
        label="True model",
        linewidth=2.5
    )

    # Fitted model
    plt.plot(
        x, y_hat,
        label="Fitted model",
        linestyle="--",
        linewidth=2.5
    )

    plt.xlabel("x", fontsize=12)
    plt.ylabel("Temperature", fontsize=12)
    plt.title("Temperature Sensor Calibration", fontsize=14)

    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
