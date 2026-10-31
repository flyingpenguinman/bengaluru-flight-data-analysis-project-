"""
config.py -- Central Configuration
===================================
All file paths, directory paths, and plot settings are defined here.
No hardcoded paths appear in any other file.
"""

import os

# ============================================================
# PROJECT PATHS
# ============================================================

# Base directory = the project root (parent of src/)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Dataset directories (read-only -- we never write to these)
DATASETS_DIR = os.path.join(BASE_DIR, "datasets")
GITHUB_DIR = os.path.join(DATASETS_DIR, "github")
OPENCITY_DIR = os.path.join(DATASETS_DIR, "opencity")

# Output directories (created automatically by main.py)
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
CHARTS_DIR = os.path.join(OUTPUT_DIR, "charts")
TABLES_DIR = os.path.join(OUTPUT_DIR, "tables")

# ============================================================
# DATASET FILE PATHS -- Only the 8 files we use
# ============================================================

# GitHub source -- domestic city-pair traffic (2015–2026, we filter 2022–2023)
CITY_CSV = os.path.join(GITHUB_DIR, "city.csv")

# OpenCity source -- Bengaluru domestic (monthly)
DOMESTIC_2024_CSV = os.path.join(OPENCITY_DIR, "bengaluru-2024-domestic.csv")
DOMESTIC_2025_CSV = os.path.join(OPENCITY_DIR, "bengaluru-2025-domestic.csv")

# OpenCity source -- Bengaluru international (quarterly)
INTL_2022_CSV = os.path.join(OPENCITY_DIR, "61743e37-3596-43c6-9003-e71a01f9845f (1).csv")
INTL_2023_CSV = os.path.join(OPENCITY_DIR, "5a825c96-aa8c-443e-b554-3ecccf175322.csv")
INTL_2024_CSV = os.path.join(OPENCITY_DIR, "bengaluru-2024-international.csv")
INTL_2025_CSV = os.path.join(OPENCITY_DIR, "bengaluru-2025-international.csv")

# ============================================================
# EXCLUDED FILES (documented for reference)
# ============================================================
# carrier.csv             -- India-wide airline data, no Bengaluru filter possible
# 61743e37-…csv           -- Exact duplicate of 61743e37-…(1).csv
# 36870515-…csv           -- Complete subset of bengaluru-2024-international.csv

# ============================================================
# PLOT SETTINGS
# ============================================================

# Default figure size for standard charts (width, height in inches)
FIG_SIZE = (12, 6)

# Larger size for heatmaps and dashboard plots
FIG_SIZE_LARGE = (14, 8)

# Resolution for saved images (dots per inch)
SAVE_DPI = 150

# Image format for saved charts
SAVE_FORMAT = "png"

# Seaborn color palette -- "muted" is accessible and professional
COLOR_PALETTE = "muted"

# Font sizes
TITLE_FONTSIZE = 14
LABEL_FONTSIZE = 12
TICK_FONTSIZE = 10

# ============================================================
# DATA NOTES -- Incomplete periods to flag in charts/tables
# ============================================================

INCOMPLETE_DATA_NOTES = {
    "domestic_2024": "Missing May (month 5) data",
    "domestic_2025": "Data available for months 1–10 only",
    "intl_2025": "Data available for Q1–Q3 only",
}
