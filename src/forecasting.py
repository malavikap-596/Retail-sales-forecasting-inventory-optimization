import pandas as pd
import matplotlib.pyplot as plt
import os

def simple_forecast(df, window=7):
    """
    Simple Time-Series Forecast using Rolling Average

    Parameters:
    df : DataFrame
    window : int (number of days for moving average)

    Returns:
    df with forecast column
    """

    # Sort data by date
    df = df.sort_values('Date')

    # Create rolling average forecast
    df['forecast'] = df['Weekly_Sales'].rolling(window=window).mean()

    # Fill initial NaN values
    df['forecast'] = df['forecast'].bfill()

    return df


def plot_forecast(df):
    """
    Plot Actual vs Forecast and save image
    """

    os.makedirs("outputs/plots", exist_ok=True)

    plt.figure(figsize=(12,6))

    plt.plot(df['Date'], df['Weekly_Sales'], label='Actual Sales')
    plt.plot(df['Date'], df['forecast'], label='Forecast (Rolling Avg)', linestyle='--')

    plt.title("Sales Forecast vs Actual")
    plt.xlabel("Date")
    plt.ylabel("Sales")
    plt.legend()

    # Save plot
    plt.savefig("outputs/plots/simple_forecast.png")

    plt.show()