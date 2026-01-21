from temperature_sensor_calibration import (
    generatedata,
    gradient_descent,
    evaluate
)

def main():
    x, y, true_y = generatedata()
    w0, w1 = gradient_descent(x, y)

    print("Estimated calibration coefficients:")
    print("w0 =", w0)
    print("w1 =", w1)

    evaluate(x, y, true_y, w0, w1)


if __name__ == "__main__":
    main()
