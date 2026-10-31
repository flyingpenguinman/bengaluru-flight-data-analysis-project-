"""
comparative_analysis.py -- Year-over-Year and Cross-Segment Comparisons
========================================================================
Compares domestic vs international trends, and year-over-year changes
for passengers and freight from Bengaluru airport.

IMPORTANT data integrity notes:
  - Domestic data is MONTHLY; international is QUARTERLY.
  - Yearly totals CAN be compared across segments since they cover the
    same calendar years.
  - Sub-yearly comparisons (month vs quarter) are NOT valid and are NOT done.
  - Years with incomplete data are clearly flagged.
  - Only years 2024–2025 have BOTH domestic and international data.
    2022–2023 have domestic (from city.csv) and international data.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from src.config import (
    FIG_SIZE, FIG_SIZE_LARGE, TITLE_FONTSIZE, LABEL_FONTSIZE,
    INCOMPLETE_DATA_NOTES,
)
from src.utils import (
    save_chart, save_table, format_number, growth_pct,
    add_bar_labels, print_section_header, setup_plot_style,
)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def _yearly_summary(df, pax_col_out="Pax From Origin", pax_col_in="Pax To Origin",
                    freight_col_out="Freight From Origin", freight_col_in="Frieght To Origin"):
    """
    Create a year-level summary of passengers and freight.

    Returns:
        DataFrame with Year, Total_Passengers, Total_Freight
    """
    yearly = df.groupby("Year").agg(
        Pax_Out=(pax_col_out, "sum"),
        Pax_In=(pax_col_in, "sum"),
        Freight_Out=(freight_col_out, "sum"),
        Freight_In=(freight_col_in, "sum"),
    ).reset_index()

    yearly["Total_Passengers"] = yearly["Pax_Out"] + yearly["Pax_In"]
    yearly["Total_Freight"] = yearly["Freight_Out"] + yearly["Freight_In"]

    return yearly


def _pct_change_series(values):
    """
    Calculate percentage change for a list/series of values.
    Returns a list with None for the first element or where computation is invalid.
    """
    result = [None]
    for i in range(1, len(values)):
        old_val = values[i - 1]
        new_val = values[i]
        # Handle NaN, None, or zero safely
        if old_val is None or new_val is None or pd.isna(old_val) or pd.isna(new_val):
            result.append(None)
        else:
            result.append(growth_pct(old_val, new_val))
    return result


# ============================================================
# ANALYSIS FUNCTIONS
# ============================================================

def compare_yearly_passenger_trends(domestic_df, intl_df):
    """
    Compare year-over-year passenger trends for domestic and international.
    Both are compared at the YEARLY TOTAL level (valid comparison).
    """
    print_section_header("YEAR-OVER-YEAR PASSENGER TREND COMPARISON")

    dom_yearly = _yearly_summary(domestic_df)[["Year", "Total_Passengers"]]
    dom_yearly = dom_yearly.rename(columns={"Total_Passengers": "Domestic_Passengers"})

    intl_yearly = _yearly_summary(intl_df)[["Year", "Total_Passengers"]]
    intl_yearly = intl_yearly.rename(columns={"Total_Passengers": "Intl_Passengers"})

    # Merge -- only years present in both datasets
    combined = dom_yearly.merge(intl_yearly, on="Year", how="outer").sort_values("Year")
    combined["Grand_Total"] = combined["Domestic_Passengers"].fillna(0) + combined["Intl_Passengers"].fillna(0)

    # Add growth percentages
    combined["Dom_Growth_Pct"] = _pct_change_series(combined["Domestic_Passengers"].tolist())
    combined["Intl_Growth_Pct"] = _pct_change_series(combined["Intl_Passengers"].tolist())
    combined["Total_Growth_Pct"] = _pct_change_series(combined["Grand_Total"].tolist())

    # Add data completeness notes
    notes = []
    for _, row in combined.iterrows():
        year = int(row["Year"])
        year_notes = []
        dom_key = f"domestic_{year}"
        intl_key = f"intl_{year}"
        if dom_key in INCOMPLETE_DATA_NOTES:
            year_notes.append(f"Dom: {INCOMPLETE_DATA_NOTES[dom_key]}")
        if intl_key in INCOMPLETE_DATA_NOTES:
            year_notes.append(f"Intl: {INCOMPLETE_DATA_NOTES[intl_key]}")
        if pd.isna(row.get("Domestic_Passengers")):
            year_notes.append("Dom: No data")
        if pd.isna(row.get("Intl_Passengers")):
            year_notes.append("Intl: No data")
        notes.append("; ".join(year_notes) if year_notes else "Complete")
    combined["Data_Note"] = notes

    save_table(combined, "comparative_yearly_passenger_trends")

    print("\n  Year-over-year passenger comparison:")
    for _, row in combined.iterrows():
        dom_val = format_number(int(row["Domestic_Passengers"])) if not pd.isna(row["Domestic_Passengers"]) else "N/A"
        intl_val = format_number(int(row["Intl_Passengers"])) if not pd.isna(row["Intl_Passengers"]) else "N/A"
        dom_g = f"{row['Dom_Growth_Pct']:+.1f}%" if row['Dom_Growth_Pct'] is not None and not pd.isna(row['Dom_Growth_Pct']) else "N/A"
        intl_g = f"{row['Intl_Growth_Pct']:+.1f}%" if row['Intl_Growth_Pct'] is not None and not pd.isna(row['Intl_Growth_Pct']) else "N/A"
        print(f"    {int(row['Year'])}: Dom={dom_val} ({dom_g}), Intl={intl_val} ({intl_g})"
              f"  [{row['Data_Note']}]")

    # --- Line chart: Passenger trends ---
    fig, ax1 = plt.subplots(figsize=FIG_SIZE)

    years_str = combined["Year"].astype(int).astype(str)

    # Plot domestic on primary axis
    dom_mask = combined["Domestic_Passengers"].notna()
    ax1.plot(years_str[dom_mask], combined.loc[dom_mask, "Domestic_Passengers"],
             marker="o", linewidth=2, color=sns.color_palette("muted")[0],
             label="Domestic")

    # Plot international on same axis (different scale may apply)
    intl_mask = combined["Intl_Passengers"].notna()
    ax1.plot(years_str[intl_mask], combined.loc[intl_mask, "Intl_Passengers"],
             marker="s", linewidth=2, color=sns.color_palette("muted")[1],
             label="International")

    ax1.set_title("Bengaluru Passenger Traffic Trends: Domestic vs International",
                  fontsize=TITLE_FONTSIZE)
    ax1.set_xlabel("Year", fontsize=LABEL_FONTSIZE)
    ax1.set_ylabel("Total Passengers", fontsize=LABEL_FONTSIZE)
    ax1.legend()

    # Incomplete year notes
    incomplete = combined[combined["Data_Note"] != "Complete"]
    if not incomplete.empty:
        note_text = "; ".join(
            [f"{int(r['Year'])}: {r['Data_Note']}" for _, r in incomplete.iterrows()]
        )
        fig.text(0.5, -0.03, f"* {note_text}", ha="center", fontsize=8,
                 style="italic", color="gray", wrap=True)

    save_chart(fig, "comparative_passenger_trends")

    return combined


def compare_yearly_freight_trends(domestic_df, intl_df):
    """
    Compare year-over-year freight trends for domestic and international.
    """
    print_section_header("YEAR-OVER-YEAR FREIGHT TREND COMPARISON")

    dom_yearly = _yearly_summary(domestic_df)[["Year", "Total_Freight"]]
    dom_yearly = dom_yearly.rename(columns={"Total_Freight": "Domestic_Freight"})

    intl_yearly = _yearly_summary(intl_df)[["Year", "Total_Freight"]]
    intl_yearly = intl_yearly.rename(columns={"Total_Freight": "Intl_Freight"})

    combined = dom_yearly.merge(intl_yearly, on="Year", how="outer").sort_values("Year")

    # Add growth percentages
    combined["Dom_Freight_Growth_Pct"] = _pct_change_series(combined["Domestic_Freight"].tolist())
    combined["Intl_Freight_Growth_Pct"] = _pct_change_series(combined["Intl_Freight"].tolist())

    # Data notes
    notes = []
    for _, row in combined.iterrows():
        year = int(row["Year"])
        year_notes = []
        dom_key = f"domestic_{year}"
        intl_key = f"intl_{year}"
        if dom_key in INCOMPLETE_DATA_NOTES:
            year_notes.append(f"Dom: {INCOMPLETE_DATA_NOTES[dom_key]}")
        if intl_key in INCOMPLETE_DATA_NOTES:
            year_notes.append(f"Intl: {INCOMPLETE_DATA_NOTES[intl_key]}")
        if pd.isna(row.get("Domestic_Freight")):
            year_notes.append("Dom: No data")
        if pd.isna(row.get("Intl_Freight")):
            year_notes.append("Intl: No data")
        notes.append("; ".join(year_notes) if year_notes else "Complete")
    combined["Data_Note"] = notes

    save_table(combined, "comparative_yearly_freight_trends")

    print("\n  Year-over-year freight comparison (source units -- likely tonnes):")
    for _, row in combined.iterrows():
        dom_val = format_number(row["Domestic_Freight"]) if not pd.isna(row["Domestic_Freight"]) else "N/A"
        intl_val = format_number(row["Intl_Freight"]) if not pd.isna(row["Intl_Freight"]) else "N/A"
        print(f"    {int(row['Year'])}: Dom={dom_val}, Intl={intl_val}")

    # --- Line chart: Freight trends ---
    fig, ax = plt.subplots(figsize=FIG_SIZE)
    years_str = combined["Year"].astype(int).astype(str)

    dom_mask = combined["Domestic_Freight"].notna()
    intl_mask = combined["Intl_Freight"].notna()

    ax.plot(years_str[dom_mask], combined.loc[dom_mask, "Domestic_Freight"],
            marker="o", linewidth=2, color=sns.color_palette("muted")[0],
            label="Domestic Freight")
    ax.plot(years_str[intl_mask], combined.loc[intl_mask, "Intl_Freight"],
            marker="s", linewidth=2, color=sns.color_palette("muted")[1],
            label="International Freight")

    ax.set_title("Bengaluru Freight Trends: Domestic vs International",
                 fontsize=TITLE_FONTSIZE)
    ax.set_xlabel("Year", fontsize=LABEL_FONTSIZE)
    ax.set_ylabel("Freight (source units -- likely tonnes)", fontsize=LABEL_FONTSIZE)
    ax.legend()

    save_chart(fig, "comparative_freight_trends")

    return combined


def compare_growth_rates(domestic_df, intl_df):
    """
    Side-by-side comparison of growth rates for passengers and freight.
    Only computed for years with complete data in both segments.
    """
    print_section_header("GROWTH RATE COMPARISON")

    dom_yearly = _yearly_summary(domestic_df)
    intl_yearly = _yearly_summary(intl_df)

    # Compute growth rates
    dom_yearly["Pax_Growth"] = _pct_change_series(dom_yearly["Total_Passengers"].tolist())
    dom_yearly["Freight_Growth"] = _pct_change_series(dom_yearly["Total_Freight"].tolist())
    intl_yearly["Pax_Growth"] = _pct_change_series(intl_yearly["Total_Passengers"].tolist())
    intl_yearly["Freight_Growth"] = _pct_change_series(intl_yearly["Total_Freight"].tolist())

    # Build comparison table
    growth_records = []
    all_years = sorted(set(dom_yearly["Year"].tolist() + intl_yearly["Year"].tolist()))

    for year in all_years:
        record = {"Year": int(year)}
        dom_row = dom_yearly[dom_yearly["Year"] == year]
        intl_row = intl_yearly[intl_yearly["Year"] == year]

        record["Dom_Pax_Growth"] = dom_row["Pax_Growth"].values[0] if len(dom_row) > 0 else None
        record["Dom_Freight_Growth"] = dom_row["Freight_Growth"].values[0] if len(dom_row) > 0 else None
        record["Intl_Pax_Growth"] = intl_row["Pax_Growth"].values[0] if len(intl_row) > 0 else None
        record["Intl_Freight_Growth"] = intl_row["Freight_Growth"].values[0] if len(intl_row) > 0 else None

        # Flag incomplete data
        year_notes = []
        if f"domestic_{int(year)}" in INCOMPLETE_DATA_NOTES:
            year_notes.append(INCOMPLETE_DATA_NOTES[f"domestic_{int(year)}"])
        if f"intl_{int(year)}" in INCOMPLETE_DATA_NOTES:
            year_notes.append(INCOMPLETE_DATA_NOTES[f"intl_{int(year)}"])
        record["Data_Note"] = "; ".join(year_notes) if year_notes else "Complete"

        # Flag invalid comparisons
        if record["Data_Note"] != "Complete":
            record["Comparison_Valid"] = "Caution -- incomplete data affects growth calculation"
        else:
            record["Comparison_Valid"] = "Valid"

        growth_records.append(record)

    growth_df = pd.DataFrame(growth_records)
    save_table(growth_df, "comparative_growth_rates")

    print("\n  Growth rates by year:")
    for _, row in growth_df.iterrows():
        dom_pax_g = f"{row['Dom_Pax_Growth']:+.1f}%" if row['Dom_Pax_Growth'] is not None and not pd.isna(row['Dom_Pax_Growth']) else "--"
        intl_pax_g = f"{row['Intl_Pax_Growth']:+.1f}%" if row['Intl_Pax_Growth'] is not None and not pd.isna(row['Intl_Pax_Growth']) else "--"
        print(f"    {int(row['Year'])}: Dom Pax {dom_pax_g}, Intl Pax {intl_pax_g} "
              f"[{row['Comparison_Valid']}]")

    # --- Bar chart: Growth rates comparison ---
    # Only show years where at least one growth value exists
    plot_data = growth_df[growth_df["Year"] > growth_df["Year"].min()].copy()

    if not plot_data.empty:
        fig, ax = plt.subplots(figsize=FIG_SIZE)
        x = np.arange(len(plot_data))
        width = 0.2

        # Plot up to 4 bars per year
        dom_pax = plot_data["Dom_Pax_Growth"].fillna(0)
        intl_pax = plot_data["Intl_Pax_Growth"].fillna(0)
        dom_frt = plot_data["Dom_Freight_Growth"].fillna(0)
        intl_frt = plot_data["Intl_Freight_Growth"].fillna(0)

        palette = sns.color_palette("muted")
        ax.bar(x - 1.5 * width, dom_pax, width, label="Dom Passengers", color=palette[0])
        ax.bar(x - 0.5 * width, intl_pax, width, label="Intl Passengers", color=palette[1])
        ax.bar(x + 0.5 * width, dom_frt, width, label="Dom Freight", color=palette[2])
        ax.bar(x + 1.5 * width, intl_frt, width, label="Intl Freight", color=palette[3])

        ax.set_xticks(x)
        ax.set_xticklabels(plot_data["Year"].astype(int).astype(str))
        ax.axhline(y=0, color="black", linewidth=0.5)
        ax.set_title("Year-over-Year Growth Rates: Passengers & Freight", fontsize=TITLE_FONTSIZE)
        ax.set_xlabel("Year", fontsize=LABEL_FONTSIZE)
        ax.set_ylabel("Growth (%)", fontsize=LABEL_FONTSIZE)
        ax.legend(loc="best", fontsize=9)

        # Annotate cautioned years
        for i, row in plot_data.iterrows():
            if "Caution" in str(row.get("Comparison_Valid", "")):
                ax.annotate("*", xy=(list(plot_data.index).index(i), 0),
                            ha="center", fontsize=14, color="red")

        fig.text(0.5, -0.02,
                 "* Growth rates for incomplete years may not reflect full-year trends.",
                 ha="center", fontsize=9, style="italic", color="gray")

        save_chart(fig, "comparative_growth_rates")

    return growth_df


def granularity_documentation():
    """
    Generate a documentation table explaining which comparisons are valid
    and which are not, based on differing data granularities.
    """
    print_section_header("DATA GRANULARITY DOCUMENTATION")

    docs = [
        {
            "Comparison": "Domestic vs International -- Yearly Totals",
            "Domestic_Granularity": "Monthly",
            "International_Granularity": "Quarterly",
            "Valid": "Yes",
            "Reason": "Both sum to the same calendar year, so yearly totals are comparable."
        },
        {
            "Comparison": "Domestic vs International -- Monthly Trends",
            "Domestic_Granularity": "Monthly",
            "International_Granularity": "Quarterly",
            "Valid": "No",
            "Reason": "International data is quarterly; monthly breakdown unavailable."
        },
        {
            "Comparison": "Year-over-Year Growth (Complete Years)",
            "Domestic_Granularity": "Monthly",
            "International_Granularity": "Quarterly",
            "Valid": "Yes",
            "Reason": "Growth can be compared at yearly level for complete years."
        },
        {
            "Comparison": "Year-over-Year Growth (Incomplete Years)",
            "Domestic_Granularity": "Monthly",
            "International_Granularity": "Quarterly",
            "Valid": "Caution",
            "Reason": "Incomplete years (2024 missing May domestic, 2025 partial) will "
                      "understate totals and distort growth rates."
        },
        {
            "Comparison": "Domestic 2022–2023 vs 2024–2025",
            "Domestic_Granularity": "Monthly (both)",
            "International_Granularity": "N/A",
            "Valid": "Yes",
            "Reason": "Both periods use monthly data from verified-compatible sources."
        },
        {
            "Comparison": "Route-level Passenger Comparison (Dom vs Intl)",
            "Domestic_Granularity": "Monthly",
            "International_Granularity": "Quarterly",
            "Valid": "No",
            "Reason": "Domestic routes are Indian cities; international are foreign cities. "
                      "Route-level cross-comparison is meaningless."
        },
    ]

    docs_df = pd.DataFrame(docs)
    save_table(docs_df, "granularity_documentation")

    print("\n  Data granularity and comparison validity:")
    for _, row in docs_df.iterrows():
        status = "[OK]" if row["Valid"] == "Yes" else ("[CAUTION]" if row["Valid"] == "Caution" else "[NO]")
        print(f"    {status} {row['Comparison']}: {row['Valid']}")
        print(f"      Reason: {row['Reason']}")

    return docs_df


# ============================================================
# MAIN ENTRY POINT
# ============================================================

def run_comparative_analysis(domestic_df, intl_df):
    """
    Run all comparative analyses. Called from the main script.
    """
    setup_plot_style()

    pax_trends = compare_yearly_passenger_trends(domestic_df, intl_df)
    freight_trends = compare_yearly_freight_trends(domestic_df, intl_df)
    growth_rates = compare_growth_rates(domestic_df, intl_df)
    granularity_docs = granularity_documentation()

    print("\n  Comparative analysis complete.")
    return {
        "pax_trends": pax_trends,
        "freight_trends": freight_trends,
        "growth_rates": growth_rates,
        "granularity_docs": granularity_docs,
    }
