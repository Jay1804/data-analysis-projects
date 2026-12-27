"""Python visualisation project: five charts from the sales data.

Run:  pip install pandas matplotlib
      python sales_visualisation.py sales_sample.csv charts
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

BLUE = "#2563eb"
source = sys.argv[1] if len(sys.argv) > 1 else "sales_sample.csv"
out = Path(sys.argv[2] if len(sys.argv) > 2 else "charts")
out.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(source, parse_dates=["order_date"])
df["revenue"] = df["quantity"] * df["unit_price"]
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})


def save(name, title):
    plt.title(title, loc="left", fontweight="bold")
    plt.tight_layout()
    plt.savefig(out / f"{name}.png", dpi=130)
    plt.close()


# 1. Trend over time
monthly = df.groupby(df["order_date"].dt.month)["revenue"].sum() / 1e5
plt.figure(figsize=(9, 4.5))
plt.plot(monthly.index, monthly.values, marker="o", linewidth=2, color=BLUE)
plt.xticks(range(1, 13), "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())
plt.ylabel("Revenue (lakh ₹)")
plt.ylim(0)
save("monthly_trend", "Monthly revenue, 2024")

# 2. Compare categories
by_category = df.groupby("category")["revenue"].sum().sort_values() / 1e5
plt.figure(figsize=(9, 3.5))
bars = plt.barh(by_category.index, by_category.values, color=BLUE)
plt.bar_label(bars, fmt="%.1f", padding=4)
plt.xlabel("Revenue (lakh ₹)")
save("category", "Revenue by category")

# 3. Two dimensions at once
grid = df.pivot_table(index="region", columns="category", values="revenue", aggfunc="sum", fill_value=0) / 1e5
plt.figure(figsize=(9, 4.5))
plt.imshow(grid.values, cmap="Blues", aspect="auto")
plt.xticks(range(len(grid.columns)), grid.columns)
plt.yticks(range(len(grid.index)), grid.index)
for i in range(len(grid.index)):
    for j in range(len(grid.columns)):
        v = grid.values[i, j]
        plt.text(j, i, f"{v:.1f}", ha="center", va="center", color="white" if v > grid.values.max() / 2 else "black")
plt.colorbar(label="Revenue (lakh ₹)")
save("region_category", "Revenue by region and category")

# 4. Distribution
plt.figure(figsize=(9, 4.5))
plt.hist(df["revenue"] / 1000, bins=20, color=BLUE, edgecolor="white")
plt.xlabel("Order value (thousand ₹)")
plt.ylabel("Number of orders")
save("order_values", "Most orders are small; a few are very large")

# 5. Ranking
top = df.groupby("customer")["revenue"].sum().nlargest(5).sort_values() / 1e5
plt.figure(figsize=(9, 4))
bars = plt.barh(top.index, top.values, color=BLUE)
plt.bar_label(bars, fmt="%.1f", padding=4)
plt.xlabel("Revenue (lakh ₹)")
save("top_customers", "Top five customers by revenue")

print(f"Saved 5 charts to {out}/")
