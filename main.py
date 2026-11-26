import numpy as np
import pandas as pd
from scipy import stats


# Function to calculate statistical measurements
def calculate_statistics(data):

    print("\n========== STATISTICAL ANALYSIS ==========")

    print("Dataset:", data)

    # Mean
    mean = np.mean(data)

    # Median
    median = np.median(data)

    # Mode
    mode = stats.mode(data, keepdims=False).mode

    # Variance
    variance = np.var(data)

    # Standard Deviation
    std_dev = np.std(data)

    # Minimum
    minimum = np.min(data)

    # Maximum
    maximum = np.max(data)

    # Range
    data_range = maximum - minimum

    # Display results
    print("\nMean:", mean)
    print("Median:", median)
    print("Mode:", mode)
    print("Variance:", variance)
    print("Standard Deviation:", std_dev)
    print("Minimum:", minimum)
    print("Maximum:", maximum)
    print("Range:", data_range)


# Function to calculate correlation
def calculate_correlation(x, y):

    correlation = np.corrcoef(x, y)[0, 1]

    print("\n========== CORRELATION ANALYSIS ==========")

    print("Correlation Coefficient:", correlation)

    if correlation > 0:
        print("Result: Positive Correlation")

    elif correlation < 0:
        print("Result: Negative Correlation")

    else:
        print("Result: No Linear Correlation")


# Main function
def main():

    print("======================================")
    print("       STATISTICAL ANALYSIS SYSTEM")
    print("======================================")

    # Get dataset from user
    data = input("\nEnter numerical values separated by spaces: ")

    # Convert input into a list
    data = [float(value) for value in data.split()]

    # Validate dataset
    if len(data) == 0:
        print("Dataset cannot be empty.")
        return

    if not np.all(np.isfinite(data)):
        print("Please enter only finite numerical values.")
        return

    # Perform statistical analysis
    calculate_statistics(data)

    # Correlation analysis
    print("\nEnter two datasets for correlation analysis.")

    x = [float(value) for value in
         input("Enter X values: ").split()]

    y = [float(value) for value in
         input("Enter Y values: ").split()]

    if len(x) != len(y) or len(x) < 2:
        print("Both datasets must have equal length and at least 2 values.")
        return

    if not np.all(np.isfinite(x)) or not np.all(np.isfinite(y)):
        print("Please enter only finite numerical values.")
        return

    if np.std(x) == 0 or np.std(y) == 0:
        print("Correlation cannot be calculated for constant datasets.")
        return

    calculate_correlation(x, y)


# Execute program
if __name__ == "__main__":
    main()