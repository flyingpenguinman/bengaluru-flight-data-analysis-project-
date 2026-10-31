"""
seasonal_analysis.py -- Seasonal Traffic Pattern Analysis
==========================================================
Analyses seasonal patterns in Bengaluru airport traffic.

Data granularity:
  - Domestic: MONTHLY data (2022–2025). We analyse monthly trends.
  - International: QUARTERLY data (2022–2025). We analyse quarterly trends.
  - We do NOT manufacture monthly data from quarterly or vice versa.

The analysis identifies high and low traffic periods based on the actual
reporting granularity of each dataset.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from src.config import (
    FIG_SIZE, FIG_SIZE_LARGE, TITLE_FONTSIZE, LABEL_FONTSIZE, TICK_FONTSIZE,
    INCOMPLETE_DATA_NOTES,
)
from src.utils import (
    save_chart, save_table, format_number, add_bar_labels,
    print_section_header, setup_plot_style,
)

# Month names for labelling
MONTH_NAMES = {1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr", 5: "May", 6: "Jun",
               7: "Jul", 8: "Aug", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec"}

QUARTER_LABELS = {1: "Q1 (Jan-Mar)", 2: "Q2 (Apr-Jun)",
                  3: "Q3 (Jul-Sep)", 4: "Q4 (Oct-Dec)"}


# ============================================================
# DOMESTIC: Monthly seasonal analysis
# ============================================================

def analyse_domestic_monthly_trends(domestic_df):
    """
    Analyse monthly trends in domestic passenger traffic.

    Creates:
      1. Heatmap of monthly traffic by year.
      2. Line chart of monthly traffic across years (for trend comparison).
      3. Table identifying high/low traffic months per year.
    """
    print_section_header("DOMESTIC SEASONAL ANALYSIS (Monthly)")

    # --- 1. Monthly traffic by year (pivot table) ---
    monthly_pivot = domestic_df.groupby(["Year", "Month"]).agg(
        Total_Passengers=("Pax From Origin", "sum"),
    ).reset_index()

    # Also add arriving passengers
    arriving = domestic_df.groupby(["Year", "Month"])["Pax To Origin"].sum().reset_index()
    arriving.columns = ["Year", "Month", "Arriving"]
    monthly_pivot = monthly_pivot.merge(arriving, on=["Year", "Month"])
    monthly_pivot["Total_Passengers"] = monthly_pivot["Total_Passengers"] + monthly_pivot["Arriving"]
    monthly_pivot = monthly_pivot.drop(columns=["Arriving"])

    # Add month names
    monthly_pivot["Month_Name"] = monthly_pivot["Month"].map(MONTH_NAMES)

    save_table(monthly_pivot, "domestic_monthly_traffic")

    # Create pivot for heatmap (Year x Month)
    heatmap_data = monthly_pivot.pivot_table(
        index="Year", columns="Month", values="Total_Passengers", aggfunc="sum"
    )
    # Replace column numbers with month names for display
    heatmap_data.columns = [MONTH_NAMES.get(m, m) for m in heatmap_data.columns]

    # --- 2. Heatmap ---
    fig, ax = plt.subplots(figsize=FIG_SIZE_LARGE)
    sns.heatmap(heatmap_data, annot=True, fmt=",.0f", cmap="YlOrRd",
                linewidths=0.5, ax=ax, cbar_kws={"label": "Total Passengers"})
    ax.set_title("Bengaluru Domestic Passenger Traffic -- Monthly Heatmap",
                 fontsize=TITLE_FONTSIZE)
    ax.set_xlabel("Month", fontsize=LABEL_FONTSIZE)
    ax.set_ylabel("Year", fontsize=LABEL_FONTSIZE)

    # Note about missing data
    fig.text(0.5, -0.02,
             "Note: Empty cells indicate no data available for that month. "
             "2024 is missing May; 2025 covers Jan–Oct only.",
             ha="center", fontsize=9, style="italic", color="gray")

    save_chart(fig, "domestic_monthly_heatmap")

    # --- 3. Line chart: Monthly trends by year ---
    fig, ax = plt.subplots(figsize=FIG_SIZE)
    for year in sorted(monthly_pivot["Year"].unique()):
        year_data = monthly_pivot[monthly_pivot["Year"] == year].sort_values("Month")
        ax.plot(year_data["Month_Name"], year_data["Total_Passengers"],
                marker="o", label=str(int(year)), linewidth=2)

    ax.set_title("Bengaluru Domestic Monthly Passenger Trends by Year",
                 fontsize=TITLE_FONTSIZE)
    ax.set_xlabel("Month", fontsize=LABEL_FONTSIZE)
    ax.set_ylabel("Total Passengers", fontsize=LABEL_FONTSIZE)
    ax.legend(title="Year")
    ax.tick_params(axis="x", rotation=45)
    plt.tight_layout()

    save_chart(fig, "domestic_monthly_trends_by_year")

    # --- 4. Identify high/low traffic months per year ---
    print("\n  High and low traffic months by year:")
    highlights = []
    for year in sorted(monthly_pivot["Year"].unique()):
        year_data = monthly_pivot[monthly_pivot["Year"] == year]
        if len(year_data) == 0:
            continue
        busiest = year_data.loc[year_data["Total_Passengers"].idxmax()]
        quietest = year_data.loc[year_data["Total_Passengers"].idxmin()]
        highlights.append({
            "Year": int(year),
            "Busiest_Month": busiest["Month_Name"],
            "Busiest_Passengers": int(busiest["Total_Passengers"]),
            "Quietest_Month": quietest["Month_Name"],
            "Quietest_Passengers": int(quietest["Total_Passengers"]),
        })
        print(f"    {int(year)}: Busiest={busiest['Month_Name']} "
              f"({format_number(int(busiest['Total_Passengers']))}), "
              f"Quietest={quietest['Month_Name']} "
              f"({format_number(int(quietest['Total_Passengers']))})")

    highlights_df = pd.DataFrame(highlights)
    save_table(highlights_df, "domestic_seasonal_highlights")

    return monthly_pivot


# ============================================================
# INTERNATIONAL: Quarterly seasonal analysis
# ============================================================

def analyse_international_quarterly_trends(intl_df):
    """
    Analyse quarterly trends in international passenger traffic.

    Creates:
      1. Heatmap of quarterly traffic by year.
      2. Line chart of quarterly trends across years.
      3. Table identifying high/low traffic quarters per year.
    """
    print_section_header("INTERNATIONAL SEASONAL ANALYSIS (Quarterly)")

    # --- 1. Quarterly traffic by year ---
    quarterly = intl_df.groupby(["Year", "Quarter"]).agg(
        Departing=("Pax From Origin", "sum"),
        Arriving=("Pax To Origin", "sum"),
    ).reset_index()
    quarterly["Total_Passengers"] = quarterly["Departing"] + quarterly["Arriving"]
    quarterly["Quarter_Label"] = quarterly["Quarter"].map(QUARTER_LABELS)

    save_table(quarterly, "intl_quarterly_traffic")

    # Create pivot for heatmap
    heatmap_data = quarterly.pivot_table(
        index="Year", columns="Quarter", values="Total_Passengers", aggfunc="sum"
    )
    heatmap_data.columns = [f"Q{int(q)}" for q in heatmap_data.columns]

    # --- 2. Heatmap ---
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.heatmap(heatmap_data, annot=True, fmt=",.0f", cmap="YlOrRd",
                linewidths=0.5, ax=ax, cbar_kws={"label": "Total Passengers"})
    ax.set_title("Bengaluru International Passenger Traffic -- Quarterly Heatmap",
                 fontsize=TITLE_FONTSIZE)
    ax.set_xlabel("Quarter", fontsize=LABEL_FONTSIZE)
    ax.set_ylabel("Year", fontsize=LABEL_FONTSIZE)

    fig.text(0.5, -0.02,
             "Note: 2025 has data for Q1–Q3 only.",
             ha="center", fontsize=9, style="italic", color="gray")

    save_chart(fig, "intl_quarterly_heatmap")

    # --- 3. Line chart: Quarterly trends by year ---
    fig, ax = plt.subplots(figsize=FIG_SIZE)
    for year in sorted(quarterly["Year"].unique()):
        year_data = quarterly[quarterly["Year"] == year].sort_values("Quarter")
        quarter_labels = [f"Q{int(q)}" for q in year_data["Quarter"]]
        ax.plot(quarter_labels, year_data["Total_Passengers"],
                marker="o", label=str(int(year)), linewidth=2)

    ax.set_title("Bengaluru International Quarterly Passenger Trends by Year",
                 fontsize=TITLE_FONTSIZE)
    ax.set_xlabel("Quarter", fontsize=LABEL_FONTSIZE)
    ax.set_ylabel("Total Passengers", fontsize=LABEL_FONTSIZE)
    ax.legend(title="Year")

    save_chart(fig, "intl_quarterly_trends_by_year")

    # --- 4. Identify high/low quarters per year ---
    print("\n  High and low traffic quarters by year:")
    highlights = []
    for year in sorted(quarterly["Year"].unique()):
        year_data = quarterly[quarterly["Year"] == year]
        if len(year_data) == 0:
            continue
        busiest = year_data.loc[year_data["Total_Passengers"].idxmax()]
        quietest = year_data.loc[year_data["Total_Passengers"].idxmin()]
        highlights.append({
            "Year": int(year),
            "Busiest_Quarter": f"Q{int(busiest['Quarter'])}",
            "Busiest_Passengers": int(busiest["Total_Passengers"]),
            "Quietest_Quarter": f"Q{int(quietest['Quarter'])}",
            "Quietest_Passengers": int(quietest["Total_Passengers"]),
        })
        print(f"    {int(year)}: Busiest=Q{int(busiest['Quarter'])} "
              f"({format_number(int(busiest['Total_Passengers']))}), "
              f"Quietest=Q{int(quietest['Quarter'])} "
              f"({format_number(int(quietest['Total_Passengers']))})")

    highlights_df = pd.DataFrame(highlights)
    save_table(highlights_df, "intl_seasonal_highlights")

    return quarterly


# ============================================================
# MAIN ENTRY POINT
# ============================================================

def run_seasonal_analysis(domestic_df, intl_df):
    """
    Run all seasonal analyses. Called from the main script.
    """
    setup_plot_style()

    dom_monthly = analyse_domestic_monthly_trends(domestic_df)
    intl_quarterly = analyse_international_quarterly_trends(intl_df)

    print("\n  Seasonal analysis complete.")
    return {
        "domestic_monthly": dom_monthly,
        "intl_quarterly": intl_quarterly,
    }
