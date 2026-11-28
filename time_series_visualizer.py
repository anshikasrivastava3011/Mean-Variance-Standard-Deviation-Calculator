
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# 1. Import data and set date as index
df = pd.read_csv(
    "fcc-forum-pageviews.csv",
    parse_dates=["date"],
    index_col="date"
)

# 2. Clean data by removing top and bottom 2.5%
df = df[
    (df["value"] >= df["value"].quantile(0.025)) &
    (df["value"] <= df["value"].quantile(0.975))
]


# 3. Draw line plot
def draw_line_plot():
    df_line = df.copy()

    fig, ax = plt.subplots(figsize=(15, 5))

    ax.plot(
        df_line.index,
        df_line["value"],
        color="red",
        linewidth=1
    )

    ax.set_title(
        "Daily freeCodeCamp Forum Page Views 5/2016-12/2019"
    )
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")

    fig.savefig("line_plot.png")
    return fig


# 4. Draw bar plot
def draw_bar_plot():
    df_bar = df.copy()

    df_bar["year"] = df_bar.index.year
    df_bar["month"] = df_bar.index.month

    # Calculate average daily views by year and month
    df_bar = (
        df_bar.groupby(["year", "month"])["value"]
        .mean()
        .unstack()
    )

    # Month names in chronological order
    df_bar.columns = [
        pd.Timestamp(2000, month, 1).strftime("%B")
        for month in df_bar.columns
    ]

    fig, ax = plt.subplots(figsize=(10, 8))

    df_bar.plot(
        kind="bar",
        ax=ax,
        legend=True
    )

    ax.set_xlabel("Years")
    ax.set_ylabel("Average Page Views")

    ax.legend(
        title="Months",
        loc="upper left"
    )

    fig.savefig("bar_plot.png")
    return fig


# 5. Draw box plot
def draw_box_plot():
    df_box = df.copy()

    # Prepare data
    df_box.reset_index(inplace=True)

    df_box["year"] = df_box["date"].dt.year
    df_box["month"] = df_box["date"].dt.strftime("%b")

    month_order = [
        "Jan", "Feb", "Mar", "Apr",
        "May", "Jun", "Jul", "Aug",
        "Sep", "Oct", "Nov", "Dec"
    ]

    # Create adjacent box plots
    fig, axes = plt.subplots(
        1, 2, figsize=(20, 7)
    )

    # Year-wise box plot
    sns.boxplot(
        data=df_box,
        x="year",
        y="value",
        ax=axes[0]
    )

    axes[0].set_title(
        "Year-wise Box Plot (Trend)"
    )
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Page Views")

    # Month-wise box plot
    sns.boxplot(
        data=df_box,
        x="month",
        y="value",
        order=month_order,
        ax=axes[1]
    )

    axes[1].set_title(
        "Month-wise Box Plot (Seasonality)"
    )
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Page Views")

    fig.savefig("box_plot.png")
    return fig

