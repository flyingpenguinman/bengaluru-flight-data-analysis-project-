"""
run_stage3.py — Execute all Stage 3 analysis modules
======================================================
Loads data using the existing data_loader, then runs each analysis module.
"""

import sys
import os

# Ensure the project root is on the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Ensure output directories exist
os.makedirs("output/charts", exist_ok=True)
os.makedirs("output/tables", exist_ok=True)

from src.data_loader import load_all_data
from src.passenger_analysis import run_passenger_analysis
from src.route_analysis import run_route_analysis
from src.freight_analysis import run_freight_analysis
from src.seasonal_analysis import run_seasonal_analysis
from src.comparative_analysis import run_comparative_analysis

def main():
    # Load data
    domestic_df, intl_df, datasets_combined = load_all_data()

    print(f"\n{'='*70}")
    print("  STAGE 3: RUNNING ALL ANALYSIS MODULES")
    print(f"{'='*70}")

    # Run each module
    pax_results = run_passenger_analysis(domestic_df, intl_df)
    route_results = run_route_analysis(domestic_df, intl_df)
    freight_results = run_freight_analysis(domestic_df, intl_df)
    seasonal_results = run_seasonal_analysis(domestic_df, intl_df)
    comparative_results = run_comparative_analysis(domestic_df, intl_df)

    # Summary
    print(f"\n{'='*70}")
    print("  STAGE 3 COMPLETE")
    print(f"{'='*70}")

    # Count outputs
    charts = [f for f in os.listdir("output/charts") if f.endswith(".png")]
    tables = [f for f in os.listdir("output/tables") if f.endswith(".csv")]
    print(f"  Charts generated: {len(charts)}")
    for c in sorted(charts):
        print(f"    - {c}")
    print(f"  Tables generated: {len(tables)}")
    for t in sorted(tables):
        print(f"    - {t}")

if __name__ == "__main__":
    main()
