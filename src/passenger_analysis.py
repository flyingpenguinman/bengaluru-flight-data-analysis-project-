"""
passenger_analysis.py -- Passenger Traffic Analysis
=====================================================
Analyses domestic and international passenger traffic from Bengaluru airport.
Includes year-wise totals, growth rates, busiest periods, and comparisons.

Data notes:
  - Domestic data is MONTHLY (2022–2025). Origin is always BENGALURU.
  - International data is QUARTERLY (2022–2025). Origin is always BENGALURU.
  - "Pax From Origin" = passengers departing Bengaluru.
  - "Pax To Origin"   = passengers arriving at Bengaluru.
  - These two granularities (monthly vs quarterly) are NOT combined.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from src.config import (
    FIG_SIZE, FIG_SIZE_LARGE, CHARTS_DIR, TABLES_DIR,
    TITLE_FONTSIZE, LABEL_FONTSIZE, TICK_FONTSIZE, INCOMPLETE_DATA_NOTES,
)
from src.utils import (
    save_chart, save_table, format_number, growth_pct,
    add_bar_labels, print_section_header, setup_plot_style,
)


# ============================================================
# HELPER: Year-wise passenger totals for a DataFrame
# ============================================================

def _yearly_passenger_totals(df, year_col="Year"):
    """
    Calculate year-wise totals for departing, arriving, and total passengers.

    Parameters:
        df       : DataFrame with 'Pax From Origin' and 'Pax To Origin' columns
        year_col : Column name for the year

    Returns:
        DataFrame with columns: Year, Departing, Arriving, Total
    """
    yearly = df.groupby(year_col).agg(
        Departing=("Pax From Origin", "sum"),
        Arriving=("Pax To Origin", "sum"),
    ).reset_index()

    # Total = departing + arriving (total passenger movements)
    yearly["Total"] = yearly["Departing"] + yearly["Arriving"]

    return yearly


def _add_growth_column(df, value_col="Total"):
    """
    Add a 'Growth_Pct' column showing year-over-year percentage change.

    Parameters:
        df        : DataFrame sorted by Year
        value_col : Column to compute growth on

    Returns:
        Same DataFrame with 'Growth_Pct' column added
    """
    growth_values = [None]  # First year has no previous year to compare
    values = df[value_col].tolist()
    for i in range(1, len(values)):
        growth_values.append(growth_pct(values[i - 1], values[i]))
    df["Growth_Pct"] = growth_values
    return df


# ============================================================
# ANALYSIS FUNCTIONS
# ============================================================

def analyse_domestic_passengers(domestic_df):
    """
    Analyse domestic passenger traffic:
      1. Year-wise totals and growth.
      2. Bar chart of yearly totals.
      3. Busiest months across all years.
    """
    print_section_header("DOMESTIC PASSENGER ANALYSIS")

    # --- 1. Year-wise totals ---
    yearly = _yearly_passenger_totals(domestic_df)
    yearly = _add_growth_column(yearly, "Total")

    # Add data completeness notes
    notes = []
    for _, row in yearly.iterrows():
        year = int(row["Year"])
        key = f"domestic_{year}"
        note = INCOMPLETE_DATA_NOTES.get(key, "Complete year")
        notes.append(note)
    yearly["Data_Note"] = notes

    print("\n  Year-wise domestic passenger totals:")
    for _, row in yearly.iterrows():
        growth_str = f"{row['Growth_Pct']:+.1f}%" if row['Growth_Pct'] is not None else "N/A"
        print(f"    {int(row['Year'])}: {format_number(int(row['Total']))} passengers "
              f"(Growth: {growth_str}) [{row['Data_Note']}]")

    save_table(yearly, "domestic_passenger_yearly_totals")

    # --- 2. Bar chart: Year-wise domestic passenger totals ---
    fig, ax = plt.subplots(figsize=FIG_SIZE)
    bars = ax.bar(yearly["Year"].astype(str), yearly["Total"], color=sns.color_palette("muted"))
    add_bar_labels(ax)
    ax.set_title("Bengaluru Domestic Passenger Traffic by Year", fontsize=TITLE_FONTSIZE)
    ax.set_xlabel("Year", fontsize=LABEL_FONTSIZE)
    ax.set_ylabel("Total Passengers (Departing + Arriving)", fontsize=LABEL_FONTSIZE)

    # Annotate incomplete years with an asterisk
    for i, row in yearly.iterrows():
        if row["Data_Note"] != "Complete year":
            ax.annotate("*", xy=(str(int(row["Year"])), row["Total"]),
                        ha="center", va="bottom", fontsize=16, color="red")

    # Add footnote for incomplete data
    incomplete_notes = yearly[yearly["Data_Note"] != "Complete year"]
    if not incomplete_notes.empty:
        footnote = "* " + "; ".join(
            [f"{int(r['Year'])}: {r['Data_Note']}" for _, r in incomplete_notes.iterrows()]
        )
        fig.text(0.5, -0.02, footnote, ha="center", fontsize=9, style="italic", color="gray")

    save_chart(fig, "domestic_passenger_yearly_totals")

    # --- 3. Busiest months (aggregate across all years) ---
    monthly = domestic_df.groupby("Month").agg(
        Departing=("Pax From Origin", "sum"),
        Arriving=("Pax To Origin", "sum"),
    ).reset_index()
    monthly["Total"] = monthly["Departing"] + monthly["Arriving"]
    monthly = monthly.sort_values("Month")

    month_names = {1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr", 5: "May", 6: "Jun",
                   7: "Jul", 8: "Aug", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec"}
    monthly["Month_Name"] = monthly["Month"].map(month_names)

    save_table(monthly, "domestic_passenger_monthly_aggregate")

    # Bar chart: monthly pattern
    fig, ax = plt.subplots(figsize=FIG_SIZE)
    ax.bar(monthly["Month_Name"], monthly["Total"], color=sns.color_palette("muted", 12))
    add_bar_labels(ax, fontsize=7)
    ax.set_title("Bengaluru Domestic Passenger Traffic by Month (All Years Combined)",
                 fontsize=TITLE_FONTSIZE)
    ax.set_xlabel("Month", fontsize=LABEL_FONTSIZE)
    ax.set_ylabel("Total Passengers", fontsize=LABEL_FONTSIZE)
    ax.tick_params(axis="x", rotation=0)

    # Note about data coverage
    fig.text(0.5, -0.02,
             "Note: May data is missing for 2024; 2025 covers months 1–10 only. "
             "Months with fewer years of data will appear lower.",
             ha="center", fontsize=9, style="italic", color="gray")

    save_chart(fig, "domestic_passenger_monthly_pattern")

    # Print busiest and quietest months
    busiest = monthly.loc[monthly["Total"].idxmax()]
    quietest = monthly.loc[monthly["Total"].idxmin()]
    print(f"\n  Busiest month (aggregate):  {busiest['Month_Name']} "
          f"({format_number(int(busiest['Total']))} passengers)")
    print(f"  Quietest month (aggregate): {quietest['Month_Name']} "
          f"({format_number(int(quietest['Total']))} passengers)")

    return yearly


def analyse_international_passengers(intl_df):
    """
    Analyse international passenger traffic:
      1. Year-wise totals and growth.
      2. Bar chart of yearly totals.
      3. Busiest quarters.
    """
    print_section_header("INTERNATIONAL PASSENGER ANALYSIS")

    # --- 1. Year-wise totals ---
    yearly = _yearly_passenger_totals(intl_df)
    yearly = _add_growth_column(yearly, "Total")

    # Add data completeness notes
    notes = []
    for _, row in yearly.iterrows():
        year = int(row["Year"])
        key = f"intl_{year}"
        note = INCOMPLETE_DATA_NOTES.get(key, "Complete year (4 quarters)")
        notes.append(note)
    yearly["Data_Note"] = notes

    print("\n  Year-wise international passenger totals:")
    for _, row in yearly.iterrows():
        growth_str = f"{row['Growth_Pct']:+.1f}%" if row['Growth_Pct'] is not None else "N/A"
        print(f"    {int(row['Year'])}: {format_number(int(row['Total']))} passengers "
              f"(Growth: {growth_str}) [{row['Data_Note']}]")

    save_table(yearly, "intl_passenger_yearly_totals")

    # --- 2. Bar chart: Year-wise international passenger totals ---
    fig, ax = plt.subplots(figsize=FIG_SIZE)
    ax.bar(yearly["Year"].astype(str), yearly["Total"], color=sns.color_palette("muted"))
    add_bar_labels(ax)
    ax.set_title("Bengaluru International Passenger Traffic by Year", fontsize=TITLE_FONTSIZE)
    ax.set_xlabel("Year", fontsize=LABEL_FONTSIZE)
    ax.set_ylabel("Total Passengers (Departing + Arriving)", fontsize=LABEL_FONTSIZE)

    # Annotate incomplete years
    for i, row in yearly.iterrows():
        if "only" in row["Data_Note"].lower():
            ax.annotate("*", xy=(str(int(row["Year"])), row["Total"]),
                        ha="center", va="bottom", fontsize=16, color="red")

    incomplete_notes = yearly[yearly["Data_Note"].str.contains("only", case=False, na=False)]
    if not incomplete_notes.empty:
        footnote = "* " + "; ".join(
            [f"{int(r['Year'])}: {r['Data_Note']}" for _, r in incomplete_notes.iterrows()]
        )
        fig.text(0.5, -0.02, footnote, ha="center", fontsize=9, style="italic", color="gray")

    save_chart(fig, "intl_passenger_yearly_totals")

    # --- 3. Busiest quarters (aggregate across all years) ---
    quarterly = intl_df.groupby("Quarter").agg(
        Departing=("Pax From Origin", "sum"),
        Arriving=("Pax To Origin", "sum"),
    ).reset_index()
    quarterly["Total"] = quarterly["Departing"] + quarterly["Arriving"]
    quarterly["Quarter_Label"] = "Q" + quarterly["Quarter"].astype(str)

    save_table(quarterly, "intl_passenger_quarterly_aggregate")

    busiest_q = quarterly.loc[quarterly["Total"].idxmax()]
    print(f"\n  Busiest quarter (aggregate):  {busiest_q['Quarter_Label']} "
          f"({format_number(int(busiest_q['Total']))} passengers)")

    return yearly


def analyse_passenger_comparison(domestic_df, intl_df):
    """
    Compare domestic vs international passenger volumes.

    IMPORTANT: Domestic data is monthly, international is quarterly.
    We compare YEARLY TOTALS only, which are valid for comparison since both
    cover the same calendar years.
    """
    print_section_header("DOMESTIC vs INTERNATIONAL PASSENGER COMPARISON")

    dom_yearly = _yearly_passenger_totals(domestic_df)
    dom_yearly = dom_yearly.rename(columns={
        "Departing": "Dom_Departing", "Arriving": "Dom_Arriving", "Total": "Dom_Total"
    })

    intl_yearly = _yearly_passenger_totals(intl_df)
    intl_yearly = intl_yearly.rename(columns={
        "Departing": "Intl_Departing", "Arriving": "Intl_Arriving", "Total": "Intl_Total"
    })

    # Merge on Year (only years present in BOTH datasets)
    comparison = dom_yearly.merge(intl_yearly, on="Year", how="inner")
    comparison["Domestic_Share_Pct"] = (
        comparison["Dom_Total"] / (comparison["Dom_Total"] + comparison["Intl_Total"]) * 100
    )
    comparison["Intl_Share_Pct"] = 100 - comparison["Domestic_Share_Pct"]

    save_table(comparison, "passenger_domestic_vs_international")

    print("\n  Yearly domestic vs international passenger comparison:")
    for _, row in comparison.iterrows():
        print(f"    {int(row['Year'])}: Domestic={format_number(int(row['Dom_Total']))}, "
              f"International={format_number(int(row['Intl_Total']))} "
              f"(Dom share: {row['Domestic_Share_Pct']:.1f}%)")

    # --- Grouped bar chart ---
    fig, ax = plt.subplots(figsize=FIG_SIZE)
    x = np.arange(len(comparison))
    width = 0.35

    ax.bar(x - width / 2, comparison["Dom_Total"], width, label="Domestic", color=sns.color_palette("muted")[0])
    ax.bar(x + width / 2, comparison["Intl_Total"], width, label="International", color=sns.color_palette("muted")[1])

    ax.set_xticks(x)
    ax.set_xticklabels(comparison["Year"].astype(int).astype(str))
    ax.set_title("Bengaluru Passenger Traffic: Domestic vs International", fontsize=TITLE_FONTSIZE)
    ax.set_xlabel("Year", fontsize=LABEL_FONTSIZE)
    ax.set_ylabel("Total Passengers", fontsize=LABEL_FONTSIZE)
    ax.legend()
    add_bar_labels(ax, fontsize=7)

    fig.text(0.5, -0.02,
             "Note: Only years with both domestic and international data are shown. "
             "Incomplete years may undercount totals.",
             ha="center", fontsize=9, style="italic", color="gray")

    save_chart(fig, "passenger_domestic_vs_international")

    return comparison


# ============================================================
# MAIN ENTRY POINT
# ============================================================

def run_passenger_analysis(domestic_df, intl_df):
    """
    Run all passenger analyses. Called from the main script.

    Parameters:
        domestic_df : Domestic DataFrame (monthly)
        intl_df     : International DataFrame (quarterly)

    Returns:
        dict with analysis results
    """
    setup_plot_style()

    dom_yearly = analyse_domestic_passengers(domestic_df)
    intl_yearly = analyse_international_passengers(intl_df)
    comparison = analyse_passenger_comparison(domestic_df, intl_df)

    print("\n  Passenger analysis complete.")
    return {
        "domestic_yearly": dom_yearly,
        "intl_yearly": intl_yearly,
        "comparison": comparison,
    }
