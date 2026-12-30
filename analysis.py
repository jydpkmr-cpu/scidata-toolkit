import pandas as pd
import matplotlib.pyplot as plt


def load_data(filename):
    """Load experimental data from a CSV file."""
    return pd.read_csv(filename)


def summarize_data(data):
    """Calculate descriptive statistics."""
    return data.describe()


def plot_data(data, x_column, y_column):
    """Plot experimental measurements."""
    plt.figure(figsize=(8, 5))
    plt.plot(data[x_column], data[y_column], marker="o")
    plt.xlabel(x_column)
    plt.ylabel(y_column)
    plt.title("Experimental Data Analysis")
    plt.grid(True)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    measurements = load_data("sample_data.csv")
    print("Experimental Data Summary:")
    print(summarize_data(measurements))
    plot_data(measurements, "Time", "Measurement")
