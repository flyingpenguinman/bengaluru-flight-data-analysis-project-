"""
data_loader.py -- Dataset Loading, Verification & Preparation
==============================================================
This module:
  1. Loads all CSV files (read-only).
  2. VERIFIES that GitHub city.csv and OpenCity domestic data are compatible
     before combining (definitions, units, direction conventions, time periods).
  3. Renames columns to a unified schema.
  4. Concatenates compatible datasets.
  5. Returns two clean DataFrames: domestic (monthly) and international (quarterly).

Original CSV files are NEVER modified.
"""

import pandas as pd
import numpy as np
from src.config import (
    CITY_CSV, DOMESTIC_2024_CSV, DOMESTIC_2025_CSV,
    INTL_2022_CSV, INTL_2023_CSV, INTL_2024_CSV, INTL_2025_CSV,
    INCOMPLETE_DATA_NOTES,
)


# ============================================================
# COLUMN MAPPING: city.csv -> OpenCity domestic schema
# ============================================================
# This mapping was VALIDATED during inspection:
#   city.csv PaxToCity2 == OpenCity "Pax From Origin" (exact match for 2024 overlap)
#   city.csv PaxFromCity2 == OpenCity "Pax To Origin"  (exact match for 2024 overlap)
#
# When City1 = BENGALURU:
#   PaxToCity2    = passengers departing Bengaluru to City2 = "Pax From Origin"
#   PaxFromCity2  = passengers arriving at Bengaluru from City2 = "Pax To Origin"

CITY_CSV_COLUMN_RENAME = {
    "City1": "Origin",
    "City2": "Dest",
    "PaxToCity2": "Pax From Origin",
    "PaxFromCity2": "Pax To Origin",
    "FreightToCity2": "Freight From Origin",
    "FreightFromCity2": "Frieght To Origin",   # Note: OpenCity has typo "Frieght"
    "MailToCity2": "Mail From Origin",
    "MailFromCity2": "Mail To Origin",
}


def _verify_domestic_compatibility():
    """
    CRITICAL VERIFICATION STEP
    ==========================
    Before combining city.csv (2022-2023) with OpenCity domestic (2024-2025),
    verify that both datasets use the same:
      1. Column definitions and units
      2. Route direction conventions
      3. Reporting periods (months)
      4. Data values (cross-check overlapping 2024 data)

    Returns:
        (is_compatible, report_lines)
        - is_compatible: True if datasets can be safely combined
        - report_lines: List of strings documenting the verification
    """
    report = []
    report.append("=" * 70)
    report.append("  DATASET COMPATIBILITY VERIFICATION")
    report.append("  city.csv (GitHub) vs OpenCity Domestic Files")
    report.append("=" * 70)

    # Load the datasets
    city_raw = pd.read_csv(CITY_CSV, low_memory=False)
    oc_2024 = pd.read_csv(DOMESTIC_2024_CSV)
    oc_2025 = pd.read_csv(DOMESTIC_2025_CSV)

    # --- CHECK 1: Column Definitions ---
    report.append("\n  CHECK 1: Column Definitions")
    report.append("  " + "-" * 50)

    city_cols = sorted(city_raw.columns.tolist())
    oc_cols = sorted(oc_2024.columns.tolist())
    report.append(f"    city.csv columns:    {city_cols}")
    report.append(f"    OpenCity columns:    {oc_cols}")

    # After renaming, city.csv should have the same columns as OpenCity
    city_renamed_cols = sorted([CITY_CSV_COLUMN_RENAME.get(c, c) for c in city_raw.columns])
    report.append(f"    city.csv (renamed):  {city_renamed_cols}")
    cols_match = set(city_renamed_cols) == set(oc_cols)
    report.append(f"    Columns match after renaming: {cols_match}")

    # --- CHECK 2: Data Types / Units ---
    report.append("\n  CHECK 2: Data Types & Units")
    report.append("  " + "-" * 50)

    # Filter city.csv for Bengaluru 2024 to compare with OpenCity 2024
    city_blr_2024 = city_raw[
        (city_raw["City1"] == "BENGALURU") & (city_raw["Year"] == 2024)
    ].copy()

    # Compare dtypes for key columns
    dtype_checks = [
        ("PaxToCity2", "Pax From Origin", "Passenger counts"),
        ("FreightToCity2", "Freight From Origin", "Freight values"),
    ]
    for city_col, oc_col, label in dtype_checks:
        city_dtype = city_blr_2024[city_col].dtype
        oc_dtype = oc_2024[oc_col].dtype
        report.append(f"    {label}: city.csv={city_dtype}, OpenCity={oc_dtype}")

    # Check if values are in the same scale (passengers should be in absolute numbers)
    city_pax_mean = city_blr_2024["PaxToCity2"].mean()
    oc_pax_mean = oc_2024["Pax From Origin"].mean()
    report.append(f"    Avg passengers per route-month: city.csv={city_pax_mean:.1f}, OpenCity={oc_pax_mean:.1f}")
    # If the scales differ by more than 100x, the units are different
    if city_pax_mean > 0 and oc_pax_mean > 0:
        ratio = city_pax_mean / oc_pax_mean
        report.append(f"    Scale ratio: {ratio:.4f} (should be ~1.0 if same units)")

    # --- CHECK 3: Route Direction Conventions ---
    report.append("\n  CHECK 3: Route Direction Convention")
    report.append("  " + "-" * 50)

    # Pick a specific route (BLR -> DELHI) and month to cross-check exact values
    delhi_city = city_blr_2024[
        (city_blr_2024["City2"] == "DELHI") & (city_blr_2024["Month"] == 1)
    ]
    delhi_oc = oc_2024[
        (oc_2024["Dest"] == "DELHI") & (oc_2024["Month"] == 1)
    ]

    cross_check_ok = False
    if len(delhi_city) > 0 and len(delhi_oc) > 0:
        city_pax_out = delhi_city.iloc[0]["PaxToCity2"]
        oc_pax_out = delhi_oc.iloc[0]["Pax From Origin"]
        city_pax_in = delhi_city.iloc[0]["PaxFromCity2"]
        oc_pax_in = delhi_oc.iloc[0]["Pax To Origin"]

        report.append(f"    Cross-check: BLR -> DELHI, Jan 2024")
        report.append(f"      Departing BLR: city.csv PaxToCity2 = {city_pax_out}, "
                      f"OpenCity Pax From Origin = {oc_pax_out}")
        report.append(f"      Arriving BLR:  city.csv PaxFromCity2 = {city_pax_in}, "
                      f"OpenCity Pax To Origin = {oc_pax_in}")

        if city_pax_out == oc_pax_out and city_pax_in == oc_pax_in:
            report.append(f"    EXACT MATCH: Direction convention is identical.")
            cross_check_ok = True
        else:
            report.append(f"    MISMATCH: Values do not match. Datasets may use different conventions.")
    else:
        report.append(f"    Could not find overlapping BLR-DELHI Jan 2024 record for cross-check.")

    # --- CHECK 4: Cross-check multiple routes ---
    report.append("\n  CHECK 4: Multi-Route Cross-Check (2024 overlap)")
    report.append("  " + "-" * 50)

    city_blr_2024_renamed = city_blr_2024.rename(columns=CITY_CSV_COLUMN_RENAME)
    # Merge on Year, Month, Dest to compare values
    merged = city_blr_2024_renamed.merge(
        oc_2024,
        on=["Year", "Month", "Dest"],
        suffixes=("_city", "_oc"),
        how="inner"
    )
    report.append(f"    Overlapping route-month records: {len(merged)}")

    if len(merged) > 0:
        # Check how many records match exactly for passenger counts
        pax_match = (merged["Pax From Origin_city"] == merged["Pax From Origin_oc"]).sum()
        pax_total = len(merged)
        report.append(f"    Exact passenger matches: {pax_match} / {pax_total} "
                      f"({100*pax_match/pax_total:.1f}%)")

        # Check freight matches (with small tolerance for floating point)
        freight_close = np.isclose(
            merged["Freight From Origin_city"].fillna(0),
            merged["Freight From Origin_oc"].fillna(0),
            atol=0.01
        ).sum()
        report.append(f"    Freight matches (within 0.01): {freight_close} / {pax_total} "
                      f"({100*freight_close/pax_total:.1f}%)")

        multi_route_ok = (pax_match / pax_total) >= 0.95  # 95% threshold
    else:
        multi_route_ok = False

    # --- CHECK 5: Reporting periods ---
    report.append("\n  CHECK 5: Reporting Periods")
    report.append("  " + "-" * 50)

    city_months = sorted(city_blr_2024["Month"].unique())
    oc_months = sorted(oc_2024["Month"].unique())
    report.append(f"    city.csv 2024 months:    {city_months}")
    report.append(f"    OpenCity 2024 months:    {oc_months}")
    report.append(f"    Months match: {city_months == oc_months}")

    # --- FINAL VERDICT ---
    is_compatible = cols_match and cross_check_ok and multi_route_ok
    report.append("\n" + "=" * 70)
    if is_compatible:
        report.append("  VERDICT: COMPATIBLE -- Datasets can be safely combined.")
        report.append("  Both sources use identical definitions, units, and conventions.")
    else:
        report.append("  VERDICT: INCOMPATIBLE -- Datasets should be analysed separately.")
        report.append("  Differences found in definitions, values, or conventions.")
    report.append("=" * 70)

    return is_compatible, report


def load_domestic_data():
    """
    Load and prepare the unified domestic DataFrame (2022–2025, monthly).

    Steps:
      1. Verify compatibility between city.csv and OpenCity domestic data.
      2. If compatible: load city.csv filtered for Bengaluru 2022–2023,
         rename columns, and concatenate with OpenCity 2024–2025.
      3. If NOT compatible: load only OpenCity 2024–2025 and document the limitation.

    Returns:
        (domestic_df, compatibility_report, datasets_combined)
        - domestic_df: pd.DataFrame with unified domestic data
        - compatibility_report: list of strings documenting the verification
        - datasets_combined: True if city.csv was included, False if only OpenCity
    """
    # Step 1: Run compatibility verification
    is_compatible, report = _verify_domestic_compatibility()

    # Print the verification report
    for line in report:
        print(line)

    # Step 2: Load OpenCity domestic files (these are always used)
    print("\n  Loading OpenCity domestic files...")
    oc_2024 = pd.read_csv(DOMESTIC_2024_CSV)
    oc_2025 = pd.read_csv(DOMESTIC_2025_CSV)
    print(f"    OpenCity 2024 domestic: {oc_2024.shape}")
    print(f"    OpenCity 2025 domestic: {oc_2025.shape}")

    if is_compatible:
        # Step 3a: Load and transform city.csv for 2022–2023
        print("\n  Loading city.csv for Bengaluru domestic 2022–2023...")
        city_raw = pd.read_csv(CITY_CSV, low_memory=False)

        # Filter: City1 = BENGALURU, Year in [2022, 2023]
        # We use City1=BENGALURU because that gives us routes FROM Bengaluru,
        # matching the OpenCity Origin=BENGALURU convention.
        city_blr = city_raw[
            (city_raw["City1"] == "BENGALURU") &
            (city_raw["Year"].isin([2022, 2023]))
        ].copy()

        print(f"    city.csv Bengaluru 2022–2023: {city_blr.shape}")

        # Rename columns to match OpenCity schema
        city_blr = city_blr.rename(columns=CITY_CSV_COLUMN_RENAME)

        # Concatenate all 4 years
        domestic_df = pd.concat([city_blr, oc_2024, oc_2025], ignore_index=True)
        datasets_combined = True
        print(f"\n  Combined domestic DataFrame: {domestic_df.shape}")
    else:
        # Step 3b: Use only OpenCity data
        print("\n  WARNING: city.csv is NOT compatible. Using only OpenCity 2024–2025.")
        domestic_df = pd.concat([oc_2024, oc_2025], ignore_index=True)
        datasets_combined = False
        print(f"\n  Domestic DataFrame (OpenCity only): {domestic_df.shape}")

    # Step 4: Sort by Year, Month, Dest for clean ordering
    domestic_df = domestic_df.sort_values(["Year", "Month", "Dest"]).reset_index(drop=True)

    # Step 5: Print summary
    print(f"\n  Domestic Data Summary:")
    print(f"    Years: {sorted(domestic_df['Year'].unique())}")
    print(f"    Total rows: {len(domestic_df)}")
    print(f"    Unique destinations: {domestic_df['Dest'].nunique()}")
    print(f"    Null values:\n{domestic_df.isnull().sum().to_string()}")

    # Step 6: Document data gaps
    print(f"\n  Known Data Gaps:")
    for key, note in INCOMPLETE_DATA_NOTES.items():
        if "domestic" in key:
            print(f"    - {key}: {note}")

    return domestic_df, report, datasets_combined


def load_international_data():
    """
    Load and prepare the unified international DataFrame (2022–2025, quarterly).

    All four files share identical columns, so they are directly concatenated.

    Returns:
        intl_df: pd.DataFrame with all international data
    """
    print("\n  Loading OpenCity international files...")

    # Load each year
    intl_2022 = pd.read_csv(INTL_2022_CSV)
    intl_2023 = pd.read_csv(INTL_2023_CSV)
    intl_2024 = pd.read_csv(INTL_2024_CSV)
    intl_2025 = pd.read_csv(INTL_2025_CSV)

    print(f"    2022 international: {intl_2022.shape}")
    print(f"    2023 international: {intl_2023.shape}")
    print(f"    2024 international: {intl_2024.shape}")
    print(f"    2025 international: {intl_2025.shape}")

    # Verify all files have the same columns before concatenating
    cols_2022 = set(intl_2022.columns)
    for year, df in [(2023, intl_2023), (2024, intl_2024), (2025, intl_2025)]:
        if set(df.columns) != cols_2022:
            print(f"    WARNING: {year} columns differ from 2022!")
            print(f"      2022: {sorted(cols_2022)}")
            print(f"      {year}: {sorted(df.columns)}")

    # Concatenate all years
    intl_df = pd.concat([intl_2022, intl_2023, intl_2024, intl_2025], ignore_index=True)

    # Sort by Year, Quarter, Dest
    intl_df = intl_df.sort_values(["Year", "Quarter", "Dest"]).reset_index(drop=True)

    # Print summary
    print(f"\n  International Data Summary:")
    print(f"    Years: {sorted(intl_df['Year'].unique())}")
    print(f"    Total rows: {len(intl_df)}")
    print(f"    Unique destinations: {intl_df['Dest'].nunique()}")
    print(f"    Null values:\n{intl_df.isnull().sum().to_string()}")

    # Document data gaps
    print(f"\n  Known Data Gaps:")
    for key, note in INCOMPLETE_DATA_NOTES.items():
        if "intl" in key:
            print(f"    - {key}: {note}")

    return intl_df


def load_all_data():
    """
    Master function: Load and return both prepared DataFrames.

    Returns:
        (domestic_df, intl_df, datasets_combined)
    """
    from src.utils import print_section_header

    print_section_header("DATA LOADING & PREPARATION")

    domestic_df, compat_report, datasets_combined = load_domestic_data()
    intl_df = load_international_data()

    # Final summary
    print("\n" + "-" * 70)
    print("  DATA LOADING COMPLETE")
    print("-" * 70)
    print(f"    Domestic:      {domestic_df.shape[0]} rows x {domestic_df.shape[1]} cols "
          f"(monthly, {sorted(domestic_df['Year'].unique())})")
    print(f"    International: {intl_df.shape[0]} rows x {intl_df.shape[1]} cols "
          f"(quarterly, {sorted(intl_df['Year'].unique())})")
    if datasets_combined:
        print("    Note: Domestic data combines GitHub city.csv (2022–2023) + OpenCity (2024–2025)")
    else:
        print("    Note: Domestic data uses OpenCity (2024–2025) only -- city.csv was incompatible")

    return domestic_df, intl_df, datasets_combined
