"""
Dataset Inspection Script for Bengaluru Airport Aviation Data Analysis
======================================================================
This script performs a read-only inspection of all CSV files in the datasets/ folder.
No modifications are made to any original files.
"""

import pandas as pd
import os
import sys

pd.set_option('display.max_columns', None)
pd.set_option('display.max_colwidth', 60)
pd.set_option('display.width', 200)

DATASETS_DIR = r"C:\bengaluru_aviation_projecyt\datasets"

# Collect all CSV files
csv_files = []
for root, dirs, files in os.walk(DATASETS_DIR):
    for f in files:
        if f.lower().endswith('.csv'):
            csv_files.append(os.path.join(root, f))

csv_files.sort()

print("=" * 100)
print("BENGALURU AIRPORT AVIATION DATA — COMPLETE DATASET INSPECTION")
print("=" * 100)

print(f"\nTotal CSV files found: {len(csv_files)}\n")
for i, fp in enumerate(csv_files, 1):
    rel = os.path.relpath(fp, DATASETS_DIR)
    size_kb = os.path.getsize(fp) / 1024
    print(f"  {i}. {rel}  ({size_kb:.1f} KB)")

# Store dataframes for cross-dataset analysis
all_dfs = {}
all_info = {}

for i, fp in enumerate(csv_files, 1):
    rel = os.path.relpath(fp, DATASETS_DIR)
    print("\n" + "=" * 100)
    print(f"FILE {i}: {rel}")
    print("=" * 100)

    try:
        df = pd.read_csv(fp, low_memory=False)
    except Exception as e:
        print(f"  ERROR reading file: {e}")
        continue

    all_dfs[rel] = df

    # --- Basic shape ---
    print(f"\n  Shape: {df.shape[0]} rows × {df.shape[1]} columns")

    # --- Columns ---
    print(f"\n  Columns ({len(df.columns)}):")
    for c in df.columns:
        print(f"    - {c}  (dtype: {df[c].dtype})")

    # --- First 5 rows ---
    print(f"\n  First 5 rows:")
    print(df.head(5).to_string(index=False))

    # --- Date range detection ---
    print(f"\n  Date / Time Analysis:")
    date_cols_found = False
    for c in df.columns:
        col_lower = c.lower()
        # Check columns that look like dates
        if any(kw in col_lower for kw in ['date', 'year', 'month', 'time', 'period']):
            unique_vals = df[c].dropna().unique()
            print(f"    Column '{c}':")
            print(f"      Unique values count: {len(unique_vals)}")
            if len(unique_vals) <= 30:
                sorted_vals = sorted(unique_vals, key=str)
                print(f"      Values: {sorted_vals}")
            else:
                print(f"      Sample (first 15): {sorted(unique_vals, key=str)[:15]}")
                print(f"      Sample (last 15):  {sorted(unique_vals, key=str)[-15:]}")
            # Try parsing as date
            try:
                parsed = pd.to_datetime(df[c], errors='coerce', dayfirst=True)
                valid_dates = parsed.dropna()
                if len(valid_dates) > 0:
                    print(f"      Date range: {valid_dates.min()} to {valid_dates.max()}")
                    years = valid_dates.dt.year.unique()
                    print(f"      Years present: {sorted(years)}")
                    date_cols_found = True
            except:
                pass

    # Also check for year-like numeric columns
    for c in df.columns:
        if df[c].dtype in ['int64', 'float64']:
            vals = df[c].dropna().unique()
            if len(vals) > 0 and all(2000 <= v <= 2030 for v in vals if not pd.isna(v)):
                print(f"    Column '{c}' appears to contain year values: {sorted(vals)}")
                date_cols_found = True

    if not date_cols_found:
        print("    No obvious date/time columns detected.")

    # --- Missing values ---
    print(f"\n  Missing Values:")
    missing = df.isnull().sum()
    total = len(df)
    has_missing = False
    for c in df.columns:
        if missing[c] > 0:
            pct = 100 * missing[c] / total
            print(f"    {c}: {missing[c]} ({pct:.1f}%)")
            has_missing = True
    if not has_missing:
        print("    No missing values found.")

    # --- Duplicates ---
    dup_count = df.duplicated().sum()
    print(f"\n  Duplicate Rows: {dup_count} out of {total} ({100*dup_count/total:.1f}%)")

    # --- Content type classification ---
    print(f"\n  Content Type Analysis:")
    col_lower_set = set(c.lower() for c in df.columns)
    all_text = ' '.join(col_lower_set)

    indicators = {
        'Flight Delays': ['delay', 'arr_delay', 'dep_delay', 'late', 'on_time', 'ontime'],
        'On-Time Performance': ['on_time', 'ontime', 'performance', 'punctual'],
        'Cancellations': ['cancel', 'cancelled', 'diverted'],
        'Passenger Traffic': ['passenger', 'pax', 'traffic', 'footfall'],
        'Flight Operations': ['flight', 'departure', 'arrival', 'carrier', 'airline', 'origin', 'dest'],
        'Airport Info': ['airport', 'iata', 'icao', 'blr', 'bengaluru', 'bangalore'],
        'Cargo': ['cargo', 'freight'],
        'Aircraft Movements': ['movement', 'atm', 'air transport'],
    }

    detected = []
    for category, keywords in indicators.items():
        for kw in keywords:
            if kw in all_text:
                detected.append(category)
                break
        # Also check data values for BLR / Bengaluru
        if category == 'Airport Info':
            for c in df.columns:
                if df[c].dtype == 'object':
                    sample = df[c].dropna().astype(str).str.upper().unique()
                    if any('BLR' in str(v) or 'BENGALURU' in str(v) or 'BANGALORE' in str(v) for v in sample[:200]):
                        if category not in detected:
                            detected.append(category)
                        break

    if detected:
        print(f"    Detected categories: {', '.join(set(detected))}")
    else:
        print("    No standard aviation categories detected from column names.")

    # --- BLR / Bengaluru check ---
    print(f"\n  Bengaluru / BLR Check:")
    blr_found = False
    for c in df.columns:
        if df[c].dtype == 'object':
            matches = df[c].astype(str).str.upper().str.contains('BLR|BENGALURU|BANGALORE', na=False)
            match_count = matches.sum()
            if match_count > 0:
                print(f"    Column '{c}': {match_count} rows contain BLR/Bengaluru/Bangalore references")
                blr_found = True
    if not blr_found:
        print("    No BLR / Bengaluru / Bangalore references found in any text column.")

    # Store info for cross-dataset analysis
    all_info[rel] = {
        'columns': list(df.columns),
        'shape': df.shape,
        'detected': list(set(detected)),
        'blr_found': blr_found,
    }

# ============================
# CROSS-DATASET ANALYSIS
# ============================
print("\n" + "=" * 100)
print("CROSS-DATASET COMPATIBILITY ANALYSIS")
print("=" * 100)

print("\n  Summary Table:")
print(f"  {'File':<60} {'Rows':>7} {'Cols':>5} {'BLR?':>5} {'Categories'}")
print(f"  {'-'*58}  {'-'*5}  {'-'*3}  {'-'*3}  {'-'*40}")
for rel, info in all_info.items():
    blr = "Yes" if info['blr_found'] else "No"
    cats = ', '.join(info['detected']) if info['detected'] else 'Unknown'
    print(f"  {rel:<60} {info['shape'][0]:>7} {info['shape'][1]:>5} {blr:>5}  {cats}")

# Check column overlap between datasets
print("\n  Column Overlap Matrix:")
rels = list(all_info.keys())
for i in range(len(rels)):
    for j in range(i + 1, len(rels)):
        cols_i = set(c.lower() for c in all_info[rels[i]]['columns'])
        cols_j = set(c.lower() for c in all_info[rels[j]]['columns'])
        common = cols_i & cols_j
        if common:
            print(f"\n    {rels[i]}  ↔  {rels[j]}")
            print(f"      Common columns: {sorted(common)}")
        else:
            print(f"\n    {rels[i]}  ↔  {rels[j]}")
            print(f"      No common columns")

print("\n" + "=" * 100)
print("INSPECTION COMPLETE")
print("=" * 100)
