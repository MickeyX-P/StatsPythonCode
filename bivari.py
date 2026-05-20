import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy.stats import linregress, pearsonr


def load_data():
    base_dir = Path(__file__).resolve().parent
    possible_files = [base_dir / "cars.csv", base_dir / "data" / "cars.csv"]
    dataset_path = next((path for path in possible_files if path.exists()), None)

    if dataset_path is None:
        raise FileNotFoundError("cars.csv not found in project root or data folder.")

    return pd.read_csv(dataset_path)


def choose_analysis():
    menu = [
        "Scatter:     Engine Size vs MPG",
        "Violin:      MPG by Transmission Type",
        "Boxplot:     Transmission vs City MPG",
        "Boxplot:     Transmission vs Highway MPG",
        "Scatter:     City MPG vs Highway MPG",
        "Stats only:  Correlation table (no chart)",
    ]

    print("\nChoose an analysis to run:")
    for number, label in enumerate(menu, start=1):
        print(f"  {number} - {label}")
    print("\nTip: run  python bivari.py 3  to skip the prompt.")

    if len(sys.argv) > 1 and sys.argv[1] in {"1", "2", "3", "4", "5", "6"}:
        return int(sys.argv[1])

    while True:
        choice = input("\nEnter 1 - 6: ").strip()
        if choice in {"1", "2", "3", "4", "5", "6"}:
            return int(choice)
        print("Invalid input. Please enter a number from 1 to 6.")


def finish_chart(title, x_label, y_label):
    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.grid(True)
    plt.show()


def print_regression(name, x_label, x_values, y_values):
    corr, p_value = pearsonr(x_values, y_values)
    slope, intercept, r_value, p_val, std_err = linregress(x_values, y_values)

    print(f"\n{name}")
    print("----------------------")
    print("Correlation coefficient:", round(corr, 3))
    print("P-value:", p_value)
    print("\nRegression Equation:")
    print(f"MPG = {intercept:.2f} + ({slope:.2f} x {x_label})")
    print("R-squared:", round(r_value**2, 3))

    return corr, p_value


def describe_correlation(corr):
    if corr < 0:
        print("\nThere is a negative relationship between engine size and MPG.")
    else:
        print("\nThere is a positive relationship between engine size and MPG.")

    if abs(corr) > 0.7:
        strength = "strong"
    elif abs(corr) > 0.4:
        strength = "moderate"
    else:
        strength = "weak"

    print(f"The correlation is {strength}.")


def engine_size_vs_mpg(df):
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x="engine_size", y="mpg", hue="transmission", s=100)
    sns.regplot(data=df, x="engine_size", y="mpg", scatter=False, color="black")
    finish_chart("Figure 1: Engine Size vs MPG", "Engine Size", "MPG")

    corr, p_value = print_regression(
        "ENGINE SIZE VS MPG",
        "Engine Size",
        df["engine_size"],
        df["mpg"],
    )
    describe_correlation(corr)


def transmission_codes(df):
    df_stats = df.copy()
    df_stats["transmission_code"] = (
        df_stats["transmission"].astype(str).str.strip().str.title()
        .map({"Manual": 0, "Automatic": 1})
    )
    return df_stats.dropna(subset=["transmission_code"])


def mpg_by_transmission(df):
    plt.figure(figsize=(10, 6))
    sns.violinplot(data=df, x="transmission", y="mpg", inner="quartile")
    sns.stripplot(data=df, x="transmission", y="mpg", color="black", size=6)
    finish_chart("Figure 2: MPG Comparison by Transmission Type", "Transmission Type", "MPG")

    df_stats = transmission_codes(df)
    corr, p_value = print_regression(
        "TRANSMISSION VS MPG",
        "TransmissionCode",
        df_stats["transmission_code"],
        df_stats["mpg"],
    )

    mean_manual = df.loc[df["transmission"].str.title() == "Manual", "mpg"].mean()
    mean_auto = df.loc[df["transmission"].str.title() == "Automatic", "mpg"].mean()
    print(f"\nMean MPG - Manual: {mean_manual:.2f}  |  Automatic: {mean_auto:.2f}")

    if p_value < 0.05:
        print("The difference is statistically significant (p < 0.05).")
    else:
        print("The difference is not statistically significant (p >= 0.05).")


def boxplot(df, column, title, y_label):
    plt.figure(figsize=(8, 6))
    sns.boxplot(data=df, x="transmission", y=column)
    finish_chart(title, "Transmission Type", y_label)


def city_vs_highway(df):
    plt.figure(figsize=(8, 6))
    sns.scatterplot(data=df, x="city_mpg", y="highway_mpg", hue="transmission", s=100)
    sns.regplot(data=df, x="city_mpg", y="highway_mpg", scatter=False, color="black")
    finish_chart("City MPG vs Highway MPG", "City MPG", "Highway MPG")


def print_correlation(df, title, first_column, second_column):
    print(f"\n{title}")
    print("-----------------------")

    if first_column not in df.columns or second_column not in df.columns:
        missing = first_column if first_column not in df.columns else second_column
        print(f"Skipped: '{missing}' column not found in dataset.")
        return

    corr, p_value = pearsonr(df[first_column], df[second_column])
    print("Correlation coefficient (r):", round(corr, 3))
    print("P-value:", p_value)


def stats_only(df):
    print("\nCOLUMNS IN DATASET:")
    print(df.columns.tolist())

    print_correlation(df, "ENGINE SIZE VS MPG", "engine_size", "mpg")
    print_correlation(df, "HORSEPOWER VS MPG", "horsepower", "mpg")
    print_correlation(df, "WEIGHT VS MPG", "weight", "mpg")


def main():
    df = load_data()
    choice = choose_analysis()

    if choice == 1:
        engine_size_vs_mpg(df)
    elif choice == 2:
        mpg_by_transmission(df)
    elif choice == 3:
        boxplot(df, "city_mpg", "Transmission Type vs City MPG", "City MPG")
    elif choice == 4:
        boxplot(df, "highway_mpg", "Transmission Type vs Highway MPG", "Highway MPG")
    elif choice == 5:
        city_vs_highway(df)
    elif choice == 6:
        stats_only(df)


if __name__ == "__main__":
    main()
