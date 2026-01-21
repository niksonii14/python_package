
# Temperature Sensor Calibration

This package provides a simple Python-based workflow to calibrate a temperature sensor using linear regression optimized with gradient descent.
It supports both **data generation** and **loading real calibration data from a CSV file**, and can be used directly via the **command line interface (CLI)** after installation.

---

## Features

* Generate synthetic calibration data
* Load calibration data from a CSV file
* Estimate calibration coefficients using gradient descent
* Evaluate the fitted model
* Run everything via CLI after installation
* Uses only high-level package functions as required

---

## Installation
```bash
pip install temperature-sensor-calibration
```

This installs the package in editable mode and allows CLI-based execution.

---

## Command Line Usage (CLI)

The CLI is implemented as a Python module and can be executed using `python -m`.
This method works independently of system PATH configuration and is fully supported.

### Show help

```bash
py -m temperature_sensor_calibration.cli --help
```

---

### Generate calibration data

```bash
py -m temperature_sensor_calibration.cli --generate
```

This will:

* Generate sensor data
* Compute calibration coefficients
* Print the estimated values to the terminal
* Display evaluation results (e.g., MSE and plots, if enabled)

---

### Load calibration data from a CSV file

```bash
py -m temperature_sensor_calibration.cli --csv calibration.csv
```

#### CSV file requirements

* Must contain **two numeric columns**
* Comma-separated values
* No header row
* Format:

  ```
  x,y
  ```

Example:

```
0.00,-3.2
0.10,6.8
0.20,16.5
0.30,26.3
```

The CSV path can be relative to the current directory or an absolute path.

---



---


## Requirements

* Python ≥ 3.9
* NumPy
* Matplotlib

Dependencies are installed automatically during installation.

---

## Author

**Nikhil Soni**

---

## License

This project is licensed under the MIT License.
