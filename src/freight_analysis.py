"""
freight_analysis.py -- Freight Traffic Analysis
=================================================
Analyses domestic and international freight trends from Bengaluru airport.

Data notes:
  - Domestic columns: 'Freight From Origin' and 'Frieght To Origin' (note typo in original data)
  - International columns: 'Freight From Origin' and 'Frieght To Origin'
  - FREIGHT UNITS: The source data does not specify units explicitly.
    Domestic freight values are small decimals (e.g., 19.54, 53.99), consistent
    with TONNES. International values are larger (e.g., 1514.79), also likely tonnes.
    We label all freight as "Freight (source units)" and note this assumption.
  - Domestic data also contains 'Mail From Origin' and 'Mail To Origin' columns.
    International data does NOT have mail columns.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from src.config import (
    FIG_SIZE, FIG_SIZE_LARGE, TITLE_FONTSIZE, LABEL_FONTSIZE, INCOMPLETE_DATA_NOTES,
)
from src.utils import (
    save_chart, save_table, format_number, growth_pct,
    add_bar_labels, print_section_header, setup_plot_style,
)

# Freight column names (preserving the typo in the original data)
FREIGHT_OUT_COL = "Freight From Origin"
FREIGHT_IN_COL = "Frieght To Origin"  # Typo from source data


# ============================================================
# ANALYSIS FUNCTIONS
# ============================================================

def analyse_domestic_freight(domestic_df):
    """
    Analyse domestic freight trends:
      1. Year-wise freight totals (outbound + inbound).
      2. Growth percentages.
      3. Top freight routes.
    """
    print_section_header("DOMESTIC FREIGHT ANALYSIS")

    # --- 1. Year-wise freight totals ---
    yearly = domestic_df.groupby("Year").agg(
        Outbound=(FREIGHT_OUT_COL, "sum"),
        Inbound=(FREIGHT_IN_COL, "sum"),
    ).reset_index()
    yearly["Total"] = yearly["Outbound"] + yearly["Inbound"]

    # Add growth
    growth_values = [None]
    totals = yearly["Total"].tolist()
    for i in range(1, len(totals)):
        growth_values.append(growth_pct(totals[i - 1], totals[i]))
    yearly["Growth_Pct"] = growth_values

    # Data notes
    notes = []
    for _, row in yearly.iterrows():
        key = f"domestic_{int(row['Year'])}"
        notes.append(INCOMPLETE_DATA_NOTES.get(key, "Complete year"))
    yearly["Data_Note"] = notes

    print("\n  Year-wise domestic freight totals (source units -- likely tonnes):")
    for _, row in yearly.iterrows():
        growth_str = f"{row['Growth_Pct']:+.1f}%" if row['Growth_Pct'] is not None else "N/A"
        print(f"    {int(row['Year'])}: {format_number(row['Total'])} "
              f"(Growth: {growth_str}) [{row['Data_Note']}]")

    save_table(yearly, "domestic_freight_yearly_totals")

    # --- 2. Bar chart ---
    fig, ax = plt.subplots(figsize=FIG_SIZE)
    x = np.arange(len(yearly))
    width = 0.35

    ax.bar(x - width / 2, yearly["Outbound"], width, label="Outbound (from BLR)",
           color=sns.color_palette("muted")[0])
    ax.bar(x + width / 2, yearly["Inbound"], width, label="Inbound (to BLR)",
           color=sns.color_palette("muted")[1])

    ax.set_xticks(x)
    ax.set_xticklabels(yearly["Year"].astype(int).astype(str))
    ax.set_title("Bengaluru Domestic Freight Traffic by Year", fontsize=TITLE_FONTSIZE)
    ax.set_xlabel("Year", fontsize=LABEL_FONTSIZE)
    ax.set_ylabel("Freight (source units -- likely tonnes)", fontsize=LABEL_FONTSIZE)
    ax.legend()
    add_bar_labels(ax, fmt="{:,.1f}", fontsize=7)

    save_chart(fig, "domestic_freight_yearly")

    # --- 3. Top domestic freight routes ---
    route_freight = domestic_df.groupby("Dest").agg(
        Outbound=(FREIGHT_OUT_COL, "sum"),
        Inbound=(FREIGHT_IN_COL, "sum"),
    ).reset_index()
    route_freight["Total"] = route_freight["Outbound"] + route_freight["Inbound"]
    route_freight = route_freight.sort_values("Total", ascending=False).head(15).reset_index(drop=True)

    save_table(route_freight, "domestic_top_freight_routes")

    print(f"\n  Top 15 domestic freight routes:")
    for i, row in route_freight.iterrows():
        print(f"    {i+1:2d}. {row['Dest']:<20s} {format_number(row['Total']):>12s}")

    # Horizontal bar chart
    fig, ax = plt.subplots(figsize=FIG_SIZE_LARGE)
    plot_data = route_freight.sort_values("Total", ascending=True)
    ax.barh(plot_data["Dest"], plot_data["Total"], color=sns.color_palette("muted", 15))
    ax.set_title("Top 15 Domestic Freight Routes from Bengaluru (All Years)", fontsize=TITLE_FONTSIZE)
    ax.set_xlabel("Total Freight (source units -- likely tonnes)", fontsize=LABEL_FONTSIZE)
    ax.set_ylabel("Destination", fontsize=LABEL_FONTSIZE)

    for i, val in enumerate(plot_data["Total"]):
        ax.text(val + plot_data["Total"].max() * 0.01, i, format_number(val),
                va="center", fontsize=8)

    save_chart(fig, "domestic_top_freight_routes")

    return yearly


def analyse_international_freight(intl_df):
    """
    Analyse international freight trends:
      1. Year-wise freight totals.
      2. Growth percentages.
      3. Top freight routes.
    """
    print_section_header("INTERNATIONAL FREIGHT ANALYSIS")

    # --- 1. Year-wise freight totals ---
    yearly = intl_df.groupby("Year").agg(
        Outbound=(FREIGHT_OUT_COL, "sum"),
        Inbound=(FREIGHT_IN_COL, "sum"),
    ).reset_index()
    yearly["Total"] = yearly["Outbound"] + yearly["Inbound"]

    # Add growth
    growth_values = [None]
    totals = yearly["Total"].tolist()
    for i in range(1, len(totals)):
        growth_values.append(growth_pct(totals[i - 1], totals[i]))
    yearly["Growth_Pct"] = growth_values

    # Data notes
    notes = []
    for _, row in yearly.iterrows():
        key = f"intl_{int(row['Year'])}"
        notes.append(INCOMPLETE_DATA_NOTES.get(key, "Complete year (4 quarters)"))
    yearly["Data_Note"] = notes

    print("\n  Year-wise international freight totals (source units -- likely tonnes):")
    for _, row in yearly.iterrows():
        growth_str = f"{row['Growth_Pct']:+.1f}%" if row['Growth_Pct'] is not None else "N/A"
        print(f"    {int(row['Year'])}: {format_number(row['Total'])} "
              f"(Growth: {growth_str}) [{row['Data_Note']}]")

    save_table(yearly, "intl_freight_yearly_totals")

    # --- 2. Bar chart ---
    fig, ax = plt.subplots(figsize=FIG_SIZE)
    x = np.arange(len(yearly))
    width = 0.35

    ax.bar(x - width / 2, yearly["Outbound"], width, label="Outbound (from BLR)",
           color=sns.color_palette("muted")[2])
    ax.bar(x + width / 2, yearly["Inbound"], width, label="Inbound (to BLR)",
           color=sns.color_palette("muted")[3])

    ax.set_xticks(x)
    ax.set_xticklabels(yearly["Year"].astype(int).astype(str))
    ax.set_title("Bengaluru International Freight Traffic by Year", fontsize=TITLE_FONTSIZE)
    ax.set_xlabel("Year", fontsize=LABEL_FONTSIZE)
    ax.set_ylabel("Freight (source units -- likely tonnes)", fontsize=LABEL_FONTSIZE)
    ax.legend()
    add_bar_labels(ax, fmt="{:,.1f}", fontsize=7)

    save_chart(fig, "intl_freight_yearly")

    # --- 3. Top international freight routes ---
    route_freight = intl_df.groupby("Dest").agg(
        Outbound=(FREIGHT_OUT_COL, "sum"),
        Inbound=(FREIGHT_IN_COL, "sum"),
    ).reset_index()
    route_freight["Total"] = route_freight["Outbound"] + route_freight["Inbound"]
    route_freight = route_freight.sort_values("Total", ascending=False).head(15).reset_index(drop=True)

    save_table(route_freight, "intl_top_freight_routes")

    print(f"\n  Top 15 international freight routes:")
    for i, row in route_freight.iterrows():
        print(f"    {i+1:2d}. {row['Dest']:<20s} {format_number(row['Total']):>12s}")

    # Horizontal bar chart
    fig, ax = plt.subplots(figsize=FIG_SIZE_LARGE)
    plot_data = route_freight.sort_values("Total", ascending=True)
    ax.barh(plot_data["Dest"], plot_data["Total"], color=sns.color_palette("muted", 15))
    ax.set_title("Top 15 International Freight Routes from Bengaluru (All Years)",
                 fontsize=TITLE_FONTSIZE)
    ax.set_xlabel("Total Freight (source units -- likely tonnes)", fontsize=LABEL_FONTSIZE)
    ax.set_ylabel("Destination", fontsize=LABEL_FONTSIZE)

    for i, val in enumerate(plot_data["Total"]):
        ax.text(val + plot_data["Total"].max() * 0.01, i, format_number(val),
                va="center", fontsize=8)

    save_chart(fig, "intl_top_freight_routes")

    return yearly


# ============================================================
# MAIN ENTRY POINT
# ============================================================

def run_freight_analysis(domestic_df, intl_df):
    """
    Run all freight analyses. Called from the main script.
    """
    setup_plot_style()

    dom_freight = analyse_domestic_freight(domestic_df)
    intl_freight = analyse_international_freight(intl_df)

    print("\n  Freight analysis complete.")
    return {
        "domestic_freight": dom_freight,
        "intl_freight": intl_freight,
    }
