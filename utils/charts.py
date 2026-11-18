
from io import BytesIO

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import matplotlib.dates as mdates

from datetime import datetime


def create_price_chart(prices, coin_name, days):
    timestamps = [
        datetime.fromtimestamp(point[0] / 1000)
        for point in prices
    ]

    values = [
        point[1]
        for point in prices
    ]

    if not values:
        raise ValueError("No price data available.")

    start_price = values[0]
    current_price = values[-1]

    change = (
        (current_price - start_price) / start_price * 100
        if start_price else 0
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    fig.patch.set_facecolor("#080d15")
    ax.set_facecolor("#101a27")

    line_color = "#00bfff" if change >= 0 else "#ff4d6d"

    ax.plot(
        timestamps,
        values,
        color=line_color,
        linewidth=2
    )

    ax.fill_between(
        timestamps,
        values,
        min(values),
        color=line_color,
        alpha=0.12
    )

    ax.set_title(
        f"{coin_name.upper()} / USD",
        color="white",
        fontsize=16,
        pad=15
    )

    ax.set_ylabel("Price (USD)", color="white")

    ax.tick_params(colors="#aab7c4")

    for spine in ax.spines.values():
        spine.set_color("#263548")

    ax.grid(
        True,
        color="#263548",
        alpha=0.5
    )

    ax.xaxis.set_major_formatter(
        mdates.DateFormatter("%d %b %H:%M")
    )

    ax.set_xlim(timestamps[0], timestamps[-1])

    fig.autofmt_xdate()
    fig.tight_layout()

    buffer = BytesIO()

    fig.savefig(
        buffer,
        format="png",
        dpi=150,
        facecolor=fig.get_facecolor()
    )

    plt.close(fig)

    buffer.seek(0)

    return buffer
