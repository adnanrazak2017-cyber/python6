

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# PART A: VISUALIZATION

def get_crypto_data():
    """Helper function to load mock crypto data."""
    return pd.DataFrame({
        "Day": [1, 2, 3, 4, 5, 6, 7],
        "Bitcoin": [40000, 42000, 41000, 45000, 44000, 46000, 48000],
        "Ethereum": [2500, 2600, 2550, 2800, 2750, 2900, 3100]
    })

def task_1_trend_line():
    """
    TASK 1: Matplotlib Line Chart
    """
    print("--- Task 1: Building a Trend Line ---")
    df = get_crypto_data()

    plt.plot(df["Day"], df["Bitcoin"], marker='o')

    plt.title("Bitcoin Price Trend Over 7 Days")
    plt.xlabel("Day")
    plt.ylabel("Bitcoin Price (USD)")

    plt.grid(True)
    plt.show()


def task_2_seaborn_comparison():
    """
    TASK 2: Seaborn Bar Chart
    """
    print("--- Task 2: Seaborn Comparison ---")

    data = pd.DataFrame({
        "Portfolio": ["Portfolio A", "Portfolio B", "Portfolio C"],
        "Total Value": [10000, 15000, 8000]
    })

    sns.barplot(x="Portfolio", y="Total Value", data=data)

    plt.title("Portfolio Value Comparison")
    plt.xlabel("Portfolio")
    plt.ylabel("Total Value (USD)")

    plt.show()


if __name__ == "__main__":
    task_1_trend_line()
    task_2_seaborn_comparison()

# PART B: TESTABLE LOGIC + PYTEST


def calculate_portfolio_total(values):
    """Returns total value of a portfolio."""
    return sum(values)


def calculate_profit(buy_price, sell_price):
    """Returns profit from a trade."""
    return sell_price - buy_price


def percentage_change(old, new):
    """Returns percentage change between two values."""
    return ((new - old) / old) * 100

# PYTEST TEST CASES

def test_calculate_portfolio_total():
    assert calculate_portfolio_total([100, 200, 300]) == 600
    assert calculate_portfolio_total([]) == 0


def test_calculate_profit():
    assert calculate_profit(100, 150) == 50
    assert calculate_profit(200, 180) == -20


def test_percentage_change():
    assert round(percentage_change(100, 150), 2) == 50.00
    assert round(percentage_change(200, 100), 2) == -50.00
