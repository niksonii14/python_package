import argparse
from temperature_sensor_calibration import (
    generatedata,
    load_csv,
    predictcoeff,
    evaluate
)

def main():
    parser = argparse.ArgumentParser(
        description="Temperature sensor calibration CLI"
    )

    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--generate",
        action="store_true",
        help="Generate synthetic calibration data"
    )
    group.add_argument(
        "--csv",
        type=str,
        help="Path to calibration CSV file"
    )

    args = parser.parse_args()
    true_y = None
    if args.generate:
        x, y, true_y = generatedata()
        
    else:
        x, y = load_csv(args.csv)

    w0, w1 = predictcoeff(x, y)

    print("Estimated calibration coefficients:")
    print("w0 =", w0)
    print("w1 =", w1)
    
    if true_y is not None:
        evaluate(x, y, true_y, w0, w1) 
          
if __name__ == "__main__":
    main()
