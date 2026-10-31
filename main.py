"""
================================================================================
Bengaluru Airport Traffic & Aviation Data Analysis (2022-2025)
================================================================================
Main Pipeline Orchestrator (Stage 4 Integration)

Description:
    This script serves as the single entry-point for the entire Bengaluru Airport
    aviation analytics pipeline. It loads, verifies, and harmonises domestic and
    international aviation datasets, then executes all five analytical modules:
      1. Passenger Traffic Analysis (trends, yearly totals, domestic vs international)
      2. Route & Corridor Analysis (top domestic/international destinations, directional balance)
      3. Freight & Cargo Analysis (volumes, growth, top cargo corridors)
      4. Seasonal Traffic Analysis (monthly patterns for domestic, quarterly for international)
      5. Comparative & Macro Analysis (YoY growth, structural granularity matrix)

Usage:
    python main.py
================================================================================
"""

import os
import sys
import time

# ------------------------------------------------------------------------------
# 1. Environment & Path Setup
# ------------------------------------------------------------------------------
# Ensure the project root directory is on the Python path
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from src.config import CHARTS_DIR, TABLES_DIR, OUTPUT_DIR
from src.utils import setup_plot_style, print_section_header
from src.data_loader import load_all_data
from src.passenger_analysis import run_passenger_analysis
from src.route_analysis import run_route_analysis
from src.freight_analysis import run_freight_analysis
from src.seasonal_analysis import run_seasonal_analysis
from src.comparative_analysis import run_comparative_analysis


def ensure_output_directories():
    """Ensure that the output directory structure exists."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(CHARTS_DIR, exist_ok=True)
    os.makedirs(TABLES_DIR, exist_ok=True)


def verify_generated_outputs():
    """
    Inspect the output directories and print a structured verification report.
    """
    charts = sorted([f for f in os.listdir(CHARTS_DIR) if f.endswith(".png")])
    tables = sorted([f for f in os.listdir(TABLES_DIR) if f.endswith(".csv")])

    print("\n" + "=" * 75)
    print("  STAGE 4: PIPELINE VERIFICATION SUMMARY")
    print("=" * 75)
    print(f"  [+] Charts directory: {CHARTS_DIR}")
    print(f"      Total PNG charts generated: {len(charts)}")
    for i, c in enumerate(charts, 1):
        print(f"        {i:2d}. {c}")

    print(f"\n  [+] Tables directory: {TABLES_DIR}")
    print(f"      Total CSV tables generated: {len(tables)}")
    for i, t in enumerate(tables, 1):
        print(f"        {i:2d}. {t}")

    print("=" * 75)
    return len(charts), len(tables)


def main():
    """Main execution entry-point."""
    start_time = time.time()

    print("\n" + "=" * 75)
    print("  BENGALURU AIRPORT AVIATION DATA ANALYSIS")
    print("  Execution Mode: Full End-to-End Analysis Pipeline")
    print("=" * 75)

    # 1. Ensure output folders exist
    ensure_output_directories()

    # 2. Set consistent styling across plots
    setup_plot_style()

    # 3. Load, verify compatibility, and prepare data
    domestic_df, intl_df, datasets_combined = load_all_data()

    # 4. Execute Analysis Modules
    print_section_header("MODULE 1: PASSENGER TRAFFIC ANALYSIS")
    pax_results = run_passenger_analysis(domestic_df, intl_df)

    print_section_header("MODULE 2: ROUTE & CORRIDOR ANALYSIS")
    route_results = run_route_analysis(domestic_df, intl_df)

    print_section_header("MODULE 3: FREIGHT & CARGO ANALYSIS")
    freight_results = run_freight_analysis(domestic_df, intl_df)

    print_section_header("MODULE 4: SEASONAL PATTERN ANALYSIS")
    seasonal_results = run_seasonal_analysis(domestic_df, intl_df)

    print_section_header("MODULE 5: COMPARATIVE & GROWTH RATE ANALYSIS")
    comp_results = run_comparative_analysis(domestic_df, intl_df)

    # 5. Output Verification
    chart_count, table_count = verify_generated_outputs()

    elapsed = time.time() - start_time
    print(f"\n  Pipeline completed successfully in {elapsed:.2f} seconds.")
    print(f"  All deliverables saved to: {OUTPUT_DIR}")
    print("=" * 75 + "\n")


if __name__ == "__main__":
    main()

