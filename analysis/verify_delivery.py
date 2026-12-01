"""Reproduce delivery, review, and geography checks from the Olist CSVs."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def read(name, **kwargs):
    return pd.read_csv(ROOT / "data" / f"olist_{name}_dataset.csv", **kwargs)


def chart(name, title, axis, values, fmt):
    fig, ax = plt.subplots(figsize=(7, 2.8))
    bars = ax.barh(list(values.index), values, color="#28647e")
    ax.bar_label(bars, fmt=fmt, padding=4)
    ax.set(title=title, xlabel=axis, xlim=(0, max(values) * 1.2))
    fig.tight_layout()
    fig.savefig(ROOT / "charts" / name, metadata={"Date": None})
    plt.close(fig)


def main():
    dates = ["order_purchase_timestamp", "order_approved_at", "order_delivered_carrier_date",
             "order_delivered_customer_date", "order_estimated_delivery_date"]
    orders = read("orders", parse_dates=dates)
    assert orders.order_id.is_unique
    # Match the original whole-day timing rules and require a promised date.
    spans = pd.DataFrame({
        "Approval": (orders[dates[1]] - orders[dates[0]]).dt.days,
        "Before carrier handoff": (orders[dates[2]] - orders[dates[1]]).dt.days,
        "Carrier to customer": (orders[dates[3]] - orders[dates[2]]).dt.days,
    })
    valid = spans.ge(0).all(axis=1) & orders[dates[4]].notna()
    sample = orders.loc[valid].copy()
    sample["late"] = (sample[dates[3]] - sample[dates[4]]).dt.days.gt(0)

    # Average repeated reviews first, so each reviewed order gets equal weight.
    reviews = read("order_reviews").groupby("order_id")["review_score"].mean()
    reviewed = sample.join(reviews, on="order_id", validate="one_to_one").dropna(subset=["review_score"])
    scores = reviewed.groupby("late")["review_score"].agg(["mean", "size"])
    print(scores)
    print(f"Review gap: {scores.loc[False, 'mean'] - scores.loc[True, 'mean']:.3f}")
    states = read("customers").set_index("customer_id")["customer_state"]
    by_state = sample.join(states, on="customer_id", validate="many_to_one").groupby("customer_state")["late"]
    geography = by_state.agg(["sum", "size", "mean"])
    print(geography.loc[["RJ", "AL"]])
    print(spans[valid].mean(), len(sample), sample.late.sum())

    (ROOT / "charts").mkdir(exist_ok=True)
    plt.rcParams.update({"svg.hashsalt": "olist-delivery", "svg.fonttype": "none"})
    chart("fulfillment-timing.svg", "Average whole days by fulfillment stage", "Days", spans[valid].mean(), "%.2f")
    chart("delivery-review-scores.svg", "Average review score per order", "Score out of 5",
          scores["mean"].rename(index={False: "On time or early", True: "Late"}), "%.2f")
    chart("late-orders-by-state.svg", "States with the most late orders", "Late orders",
          geography["sum"].nlargest(5).sort_values(), "%.0f")


if __name__ == "__main__":
    main()
