"""
Name: Divyanshu Kumar
Roll Number: RU-25-10487
Unit: 5
Question Number: 5.3 - Executive Business Analytics Dashboard
"""

import matplotlib.pyplot as plt
import numpy as np


def main() -> None:
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    revenue = np.array([120, 135, 142, 138, 155, 170, 165, 180, 190, 210, 225, 240])
    expenses = np.array([85, 92, 95, 90, 102, 110, 108, 115, 120, 132, 140, 150])
    profit = revenue - expenses
    ad_spend = np.array([12, 14, 15, 13, 18, 22, 20, 25, 26, 30, 34, 38])

    categories = ["Electronics", "Clothing", "Home", "Books", "Sports"]
    cat_sales = [520, 380, 290, 180, 240]

    rng = np.random.default_rng(42)
    order_values = rng.normal(loc=2500, scale=650, size=200)

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    fig.suptitle("Executive Business Analytics Dashboard (2026)", fontsize=15, fontweight="bold")

    # 1. Line plot
    axes[0, 0].plot(months, revenue, marker="o", label="Revenue ($k)")
    axes[0, 0].plot(months, expenses, marker="s", label="Expenses ($k)")
    axes[0, 0].set_title("Monthly Revenue vs. Expenses")
    axes[0, 0].set_ylabel("Amount ($k)")
    axes[0, 0].grid(True, linestyle="--", alpha=0.5)
    axes[0, 0].legend()

    # 2. Scatter plot
    axes[0, 1].scatter(ad_spend, profit, color="teal", s=60, alpha=0.85, label="Months")
    axes[0, 1].set_title("Ad Spend vs. Profit")
    axes[0, 1].set_xlabel("Ad Spend ($k)")
    axes[0, 1].set_ylabel("Profit ($k)")
    axes[0, 1].grid(True, linestyle="--", alpha=0.5)
    axes[0, 1].legend()

    # 3. Bar chart
    axes[1, 0].bar(categories, cat_sales, color=["#1f4e78", "#2e75b6", "#5b9bd5", "#9dc3e6", "#4472c4"])
    axes[1, 0].set_title("Category-wise Sales")
    axes[1, 0].set_ylabel("Sales ($k)")
    axes[1, 0].grid(axis="y", linestyle="--", alpha=0.5)

    # 4. Histogram
    axes[1, 1].hist(order_values, bins=18, color="#3b7a57", edgecolor="white", alpha=0.9)
    axes[1, 1].set_title("Order Value Distribution")
    axes[1, 1].set_xlabel("Order Value (Rs.)")
    axes[1, 1].set_ylabel("Frequency")
    axes[1, 1].grid(axis="y", linestyle="--", alpha=0.5)

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.savefig("dashboard.png", dpi=150)
    print("Dashboard saved as dashboard.png")


if __name__ == "__main__":
    main()
