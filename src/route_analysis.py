"""
route_analysis.py -- Route-wise Traffic Analysis
==================================================
Analyses the busiest routes from Bengaluru airport (domestic and international).
Includes top destinations, route-wise passenger traffic, and directional comparisons.

Data notes:
  - Origin is always BENGALURU in all datasets.
  - "Pax From Origin" = passengers departing Bengaluru TO destination.
  - "Pax To Origin"   = passengers arriving AT Bengaluru FROM destination.
  - Each row represents one direction: Bengaluru -> Dest.
  - To avoid double-counting, we report departing and arriving separately
    OR sum them as "total movements on the route".
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from src.config import (
    FIG_SIZE, FIG_SIZE_LARGE, TITLE_FONTSIZE, LABEL_FONTSIZE, TICK_FONTSIZE,
)
from src.utils import (
    save_chart, save_table, format_number, add_bar_labels,
    print_section_header, setup_plot_style,
)


# ============================================================
# HELPER: Route-level aggregation
# ============================================================

def _route_totals(df, top_n=20):
    """
    Aggregate passenger traffic by destination (route = Bengaluru <-> Dest).

    Parameters:
        df    : DataFrame with 'Dest', 'Pax From Origin', 'Pax To Origin'
        top_n : Number of top routes to return

    Returns:
        DataFrame sorted by Total descending, with top_n rows
    """
    route_df = df.groupby("Dest").agg(
        Departing=("Pax From Origin", "sum"),
        Arriving=("Pax To Origin", "sum"),
    ).reset_index()

    # Total movements on the route (both directions combined)
    route_df["Total"] = route_df["Departing"] + route_df["Arriving"]

    # Sort by total traffic, descending
    route_df = route_df.sort_values("Total", ascending=False).head(top_n).reset_index(drop=True)

    return route_df


# ============================================================
# ANALYSIS FUNCTIONS
# ============================================================

def analyse_top_domestic_routes(domestic_df, top_n=15):
    """
    Identify and visualise the top domestic destinations from Bengaluru.
    """
    print_section_header("TOP DOMESTIC ROUTES FROM BENGALURU")

    route_df = _route_totals(domestic_df, top_n=top_n)

    print(f"\n  Top {top_n} domestic destinations by total passenger traffic:")
    for i, row in route_df.iterrows():
        print(f"    {i+1:2d}. {row['Dest']:<20s} {format_number(int(row['Total'])):>12s} passengers")

    save_table(route_df, "domestic_top_routes")

    # --- Horizontal bar chart ---
    fig, ax = plt.subplots(figsize=FIG_SIZE_LARGE)
    route_plot = route_df.sort_values("Total", ascending=True)  # Reverse for horizontal bars
    ax.barh(route_plot["Dest"], route_plot["Total"], color=sns.color_palette("muted", top_n))
    ax.set_title(f"Top {top_n} Domestic Destinations from Bengaluru (All Years)",
                 fontsize=TITLE_FONTSIZE)
    ax.set_xlabel("Total Passengers (Departing + Arriving)", fontsize=LABEL_FONTSIZE)
    ax.set_ylabel("Destination", fontsize=LABEL_FONTSIZE)

    # Add value labels
    for i, (val, name) in enumerate(zip(route_plot["Total"], route_plot["Dest"])):
        ax.text(val + route_plot["Total"].max() * 0.01, i, format_number(int(val)),
                va="center", fontsize=8)

    save_chart(fig, "domestic_top_routes")

    return route_df


def analyse_top_international_routes(intl_df, top_n=15):
    """
    Identify and visualise the top international destinations from Bengaluru.
    """
    print_section_header("TOP INTERNATIONAL ROUTES FROM BENGALURU")

    route_df = _route_totals(intl_df, top_n=top_n)

    print(f"\n  Top {top_n} international destinations by total passenger traffic:")
    for i, row in route_df.iterrows():
        print(f"    {i+1:2d}. {row['Dest']:<20s} {format_number(int(row['Total'])):>12s} passengers")

    save_table(route_df, "intl_top_routes")

    # --- Horizontal bar chart ---
    fig, ax = plt.subplots(figsize=FIG_SIZE_LARGE)
    route_plot = route_df.sort_values("Total", ascending=True)
    ax.barh(route_plot["Dest"], route_plot["Total"], color=sns.color_palette("muted", top_n))
    ax.set_title(f"Top {top_n} International Destinations from Bengaluru (All Years)",
                 fontsize=TITLE_FONTSIZE)
    ax.set_xlabel("Total Passengers (Departing + Arriving)", fontsize=LABEL_FONTSIZE)
    ax.set_ylabel("Destination", fontsize=LABEL_FONTSIZE)

    for i, (val, name) in enumerate(zip(route_plot["Total"], route_plot["Dest"])):
        ax.text(val + route_plot["Total"].max() * 0.01, i, format_number(int(val)),
                va="center", fontsize=8)

    save_chart(fig, "intl_top_routes")

    return route_df


def analyse_directional_traffic(domestic_df, intl_df, top_n=10):
    """
    Compare departing vs arriving traffic for the busiest routes.
    This shows whether more people fly TO or FROM Bengaluru on each route.
    """
    print_section_header("DIRECTIONAL TRAFFIC COMPARISON (TOP ROUTES)")

    for label, df, prefix in [("Domestic", domestic_df, "domestic"),
                               ("International", intl_df, "intl")]:

        route_df = _route_totals(df, top_n=top_n)

        # Calculate net flow: positive = more departing, negative = more arriving
        route_df["Net_Flow"] = route_df["Departing"] - route_df["Arriving"]
        route_df["Flow_Direction"] = route_df["Net_Flow"].apply(
            lambda x: "More Departing" if x > 0 else "More Arriving"
        )

        save_table(route_df, f"{prefix}_directional_traffic")

        print(f"\n  {label} -- Top {top_n} routes directional comparison:")
        for _, row in route_df.iterrows():
            print(f"    {row['Dest']:<20s} Dep: {format_number(int(row['Departing'])):>10s}  "
                  f"Arr: {format_number(int(row['Arriving'])):>10s}  "
                  f"Net: {format_number(int(row['Net_Flow'])):>10s} ({row['Flow_Direction']})")

        # --- Grouped horizontal bar chart: Departing vs Arriving ---
        fig, ax = plt.subplots(figsize=FIG_SIZE_LARGE)
        y = np.arange(top_n)
        height = 0.35

        route_plot = route_df.sort_values("Total", ascending=True)
        ax.barh(y - height / 2, route_plot["Departing"], height,
                label="Departing from BLR", color=sns.color_palette("muted")[0])
        ax.barh(y + height / 2, route_plot["Arriving"], height,
                label="Arriving to BLR", color=sns.color_palette("muted")[1])

        ax.set_yticks(y)
        ax.set_yticklabels(route_plot["Dest"])
        ax.set_title(f"{label} Routes: Departing vs Arriving Traffic (Top {top_n})",
                     fontsize=TITLE_FONTSIZE)
        ax.set_xlabel("Passengers", fontsize=LABEL_FONTSIZE)
        ax.legend(loc="lower right")

        save_chart(fig, f"{prefix}_directional_traffic")


def analyse_busiest_route_by_year(domestic_df, intl_df):
    """
    Identify the single busiest route for each year (domestic and international).
    """
    print_section_header("BUSIEST ROUTE BY YEAR")

    results = []
    for label, df, period_col in [("Domestic", domestic_df, "Month"),
                                   ("International", intl_df, "Quarter")]:
        for year in sorted(df["Year"].unique()):
            year_data = df[df["Year"] == year]
            route_totals = year_data.groupby("Dest").agg(
                Total=("Pax From Origin", "sum"),
            ).reset_index()
            # Add arriving passengers
            arriving = year_data.groupby("Dest")["Pax To Origin"].sum().reset_index()
            arriving.columns = ["Dest", "Arriving"]
            route_totals = route_totals.merge(arriving, on="Dest")
            route_totals["Total"] = route_totals["Total"] + route_totals["Arriving"]

            busiest = route_totals.loc[route_totals["Total"].idxmax()]
            results.append({
                "Type": label,
                "Year": int(year),
                "Busiest_Route": busiest["Dest"],
                "Total_Passengers": int(busiest["Total"]),
            })
            print(f"  {label} {int(year)}: {busiest['Dest']} "
                  f"({format_number(int(busiest['Total']))} passengers)")

    results_df = pd.DataFrame(results)
    save_table(results_df, "busiest_route_by_year")

    return results_df


# ============================================================
# MAIN ENTRY POINT
# ============================================================

def run_route_analysis(domestic_df, intl_df):
    """
    Run all route analyses. Called from the main script.
    """
    setup_plot_style()

    dom_routes = analyse_top_domestic_routes(domestic_df)
    intl_routes = analyse_top_international_routes(intl_df)
    analyse_directional_traffic(domestic_df, intl_df)
    busiest_by_year = analyse_busiest_route_by_year(domestic_df, intl_df)

    print("\n  Route analysis complete.")
    return {
        "domestic_routes": dom_routes,
        "intl_routes": intl_routes,
        "busiest_by_year": busiest_by_year,
    }
