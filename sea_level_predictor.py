
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np


def draw_plot():

    # 1. Read data from file
    df = pd.read_csv("epa-sea-level.csv")

    # 2. Create scatter plot
    fig, ax = plt.subplots(figsize=(12, 6))

    ax.scatter(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )

    # 3. Create first line of best fit (all years)
    res = linregress(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )

    years = np.arange(df["Year"].min(), 2051)

    ax.plot(
        years,
        res.slope * years + res.intercept,
        color="red"
    )

    # 4. Create second line of best fit (2000 onwards)
    df_recent = df[df["Year"] >= 2000]

    res_recent = linregress(
        df_recent["Year"],
        df_recent["CSIRO Adjusted Sea Level"]
    )

    years_recent = np.arange(2000, 2051)

    ax.plot(
        years_recent,
        res_recent.slope * years_recent + res_recent.intercept,
        color="green"
    )

    # 5. Add labels and title
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")

    # 6. Save plot and return figure
    fig.savefig("sea_level_plot.png")

    return fig
