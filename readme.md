# Bengaluru Airport Traffic and Aviation Data Analysis (2022–2025)

An end-to-end Python data analytics project examining passenger movements, route networks, cargo flows, seasonality, and year-over-year trends for **Kempegowda International Airport, Bengaluru (BLR)** using open civil aviation datasets.

---

## 1. Project Overview & Objectives

Kempegowda International Airport Bengaluru is one of India's busiest aviation hubs and a primary gateway to South India. This project unifies and analyzes civil aviation data spanning 2022 to 2025 across domestic and international operations.

### Key Objectives:
1. **Data Ingestion & Integrity Verification**: Establish an automated, repeatable ingestion pipeline that verifies definitions, units, direction conventions, and values across disparate data sources without altering original files.
2. **Passenger Traffic Dynamics**: Quantify total passenger volumes, growth trajectories, and the proportional split between domestic and international traffic.
3. **Route & Corridor Analysis**: Identify the highest-density city pairs, directional symmetry (inbound vs. outbound), and track the busiest routes over time.
4. **Freight & Cargo Analysis**: Evaluate domestic and international cargo volumes, key air freight destinations, and trade flow balances.
5. **Seasonal Patterns**: Uncover peak and off-peak travel periods respecting the underlying reporting granularity of each segment (monthly vs. quarterly).
6. **Comparative Insights**: Document structural data granularity constraints and evaluate multi-year performance trends.

---

## 2. Dataset Descriptions & Sources

The project utilizes open civil aviation datasets sourced from DGCA records via GitHub and OpenCity repositories. All original raw files in `datasets/` remain **strictly read-only and unmodified**.

### Ingested Datasets:
| Source | File Name | Scope | Granularity | Period Covered | Included Rows |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **GitHub** | `datasets/github/city.csv` | Domestic city pairs across India | Monthly | 2022–2023 (filtered for BLR) | 1,448 rows |
| **OpenCity** | `bengaluru-2024-domestic.csv` | Bengaluru domestic routes | Monthly | 2024 (missing May) | 807 rows |
| **OpenCity** | `bengaluru-2025-domestic.csv` | Bengaluru domestic routes | Monthly | 2025 (Jan–Oct) | 762 rows |
| **OpenCity** | `61743e37-3596-43c6-9003-e71a01f9845f (1).csv` | Bengaluru international routes | Quarterly | 2022 (Q1–Q4) | 96 rows |
| **OpenCity** | `5a825c96-aa8c-443e-b554-3ecccf175322.csv` | Bengaluru international routes | Quarterly | 2023 (Q1–Q4) | 99 rows |
| **OpenCity** | `bengaluru-2024-international.csv` | Bengaluru international routes | Quarterly | 2024 (Q1–Q4) | 114 rows |
| **OpenCity** | `bengaluru-2025-international.csv` | Bengaluru international routes | Quarterly | 2025 (Q1–Q3) | 104 rows |

### Excluded / Redundant Files:
- `carrier.csv` (GitHub): Contains India-wide airline fleet totals without airport-specific origin/destination breakdowns; impossible to filter specifically for Bengaluru.
- `61743e37-3596-43c6-9003-e71a01f9845f.csv` (OpenCity): Exact byte-for-byte duplicate of `61743e37-3596-43c6-9003-e71a01f9845f (1).csv`.
- `36870515-ec9b-4ef6-a711-df88329c1d1d.csv` (OpenCity): Strict 38-row subset of `bengaluru-2024-international.csv`.

---

## 3. Technologies & Python Libraries Used

The project is built entirely in Python using core standard data science libraries:
- **Python 3.11+**
- **pandas**: Data cleaning, schema mapping, time-series grouping, pivot tables, and statistical summaries.
- **numpy**: Numerical calculations, floating-point tolerance verifications, and array operations.
- **matplotlib**: Underlying chart generation, figure layout controls, and high-DPI export.
- **seaborn**: Visual styling, heatmaps, and accessible color palettes.
- **Python Standard Library** (`os`, `sys`, `time`): Path manipulation, environment validation, and execution logging.

---

## 4. Project Folder Structure

```
bengaluru_aviation_projecyt/
│
├── datasets/                                # Read-only original source datasets
│   ├── github/
│   │   ├── carrier.csv                      # India-wide airline totals (excluded)
│   │   └── city.csv                         # Domestic city-pair data (2015-2026)
│   └── opencity/
│       ├── 36870515-...csv                  # Redundant subset (excluded)
│       ├── 5a825c96-...csv                  # International 2023 (quarterly)
│       ├── 61743e37-... (1).csv             # International 2022 (quarterly)
│       ├── 61743e37-...csv                  # Duplicate file (excluded)
│       ├── bengaluru-2024-domestic.csv      # Domestic 2024 (monthly)
│       ├── bengaluru-2024-international.csv # International 2024 (quarterly)
│       ├── bengaluru-2025-domestic.csv      # Domestic 2025 (monthly, 10 mos)
│       └── bengaluru-2025-international.csv # International 2025 (quarterly, Q1-Q3)
│
├── output/                                  # Automatically generated deliverables
│   ├── charts/                              # 19 High-resolution PNG figures
│   └── tables/                              # 22 Statistical summary CSV tables
│
├── src/                                     # Modular analysis source code
│   ├── __init__.py                          # Package initialization
│   ├── config.py                            # Central paths, plot settings & gap notes
│   ├── utils.py                             # Chart/table savers, formatters, styles
│   ├── data_loader.py                       # Automated verification & unified loader
│   ├── passenger_analysis.py                # Passenger volumes & Dom vs Intl analysis
│   ├── route_analysis.py                    # Top routes, busiest tracking, balance
│   ├── freight_analysis.py                  # Freight/cargo volume & corridor analysis
│   ├── seasonal_analysis.py                 # Monthly & quarterly seasonal heatmaps
│   └── comparative_analysis.py              # Multi-year growth & granularity matrix
│
├── inspect_datasets.py                      # Exploratory data profiling script (Stage 1)
├── cross_analysis.py                        # Dataset overlap & subset checking (Stage 1)
├── validate_mapping.py                      # Column and value cross-check (Stage 2)
├── test_loading.py                          # Data loader verification test (Stage 2)
├── run_stage3.py                            # Stage 3 runner script
├── main.py                                  # Stage 4 unified master orchestrator
├── requirements.txt                         # Project dependencies
└── README.md                                # Project documentation
```

---

## 5. Installation Instructions

1. **Clone or navigate to the project directory**:
   ```bash
   cd c:\bengaluru_aviation_projecyt
   ```

2. **(Optional) Create and activate a Python virtual environment**:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On Linux / macOS:
   source venv/bin/activate
   ```

3. **Install required dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 6. Execution Instructions

Run the complete analysis pipeline with a single command from the project root:

```bash
python main.py
```

### What Happens During Execution:
1. **Directory Preparation**: Ensures `output/charts/` and `output/tables/` exist.
2. **Compatibility Verification**: Runs 5 automated integrity checks between `city.csv` and OpenCity files:
   - Column name mapping and definition alignment.
   - Data types and passenger scale check (~1.0x ratio).
   - Direction convention validation on known corridor (BLR–DELHI, Jan 2024: 100% exact match).
   - Multi-route cross-check on 613 overlapping records (100% match on passengers and freight).
   - Reporting period alignment.
3. **Data Assembly**: Compiles unified DataFrames:
   - Domestic: 3,017 rows $\times$ 10 columns (97 unique destinations, 2022–2025).
   - International: 413 rows $\times$ 8 columns (44 unique destinations, 2022–2025).
4. **Execution of 5 Analysis Modules**: Sequentially calculates statistics, generates figures, and writes tables.
5. **Output Verification Summary**: Audits and prints all 19 generated charts and 22 generated tables with execution timing.

---

## 7. Analysis Modules & Their Purpose

| Module | Source File | Core Functions & Deliverables |
| :--- | :--- | :--- |
| **1. Passenger Analysis** | `src/passenger_analysis.py` | Calculates annual passenger totals, departures vs. arrivals, YoY passenger growth, and domestic vs. international traffic share. |
| **2. Route Analysis** | `src/route_analysis.py` | Determines top domestic and international destinations, evaluates route-level directional balance, and tracks the busiest route each year. |
| **3. Freight Analysis** | `src/freight_analysis.py` | Evaluates domestic vs. international air cargo trends, outbound vs. inbound freight balance, and identifies top cargo hubs. |
| **4. Seasonal Analysis** | `src/seasonal_analysis.py` | Analyzes monthly seasonal patterns for domestic traffic and quarterly patterns for international traffic using heatmaps and trend lines. |
| **5. Comparative Analysis** | `src/comparative_analysis.py` | Synthesizes multi-year YoY growth across complete and incomplete years, documents comparison validity, and enforces data integrity rules. |

---

## 8. Important Findings & Aviation Insights

All findings are derived directly from the verified data:

### A. Passenger Traffic & Growth
- **Domestic Traffic Dominance**: Domestic passenger traffic represents **85% to 88%** of total airport volume, while international accounts for **12% to 15%**.
- **Post-Pandemic Recovery & Expansion**:
  - **Domestic Passenger Totals**:
    - 2022: **22,818,754** passengers
    - 2023: **30,038,426** passengers (**+31.6%** YoY growth)
    - 2024: **31,835,620** passengers (**+6.0%** YoY growth, *note: missing May*)
    - 2025: **29,790,801** passengers (*Jan–Oct, 10 months only*)
  - **International Passenger Totals**:
    - 2022: **2,863,833** passengers
    - 2023: **4,200,675** passengers (**+46.7%** YoY growth)
    - 2024: **5,077,997** passengers (**+20.9%** YoY growth)
    - 2025: **4,726,912** passengers (*Q1–Q3 only*)

### B. Busiest Routes & Corridor Dynamics
- **Top Domestic Corridors (Cumulative 2022–2025)**:
  1. **DELHI**: 16,802,883 passengers (Departing: 8,421,293; Arriving: 8,381,590) — *Undisputed #1 domestic route every single year (~3.7M–4.7M pax/yr)*.
  2. **MUMBAI**: 14,613,304 passengers (Departing: 7,260,706; Arriving: 7,352,598).
  3. **HYDERABAD**: 7,859,328 passengers.
  4. **KOLKATA**: 7,493,617 passengers.
  5. **PUNE**: 6,287,032 passengers.
- **Top International Corridors (Cumulative 2022–2025)**:
  1. **DUBAI**: 3,081,321 passengers (Departing: 1,570,730; Arriving: 1,510,591) — *Undisputed #1 international route every single year (~650k–890k pax/yr)*.
  2. **SINGAPORE**: 1,736,387 passengers.
  3. **ABU DHABI**: 1,296,756 passengers.
  4. **DOHA**: 1,182,624 passengers.
  5. **BANGKOK**: 1,000,009 passengers.
  - *Long-haul gateways*: **LONDON (Heathrow)**: 927,585 passengers; **FRANKFURT**: 776,279 passengers.
- **Directional Symmetry**: Across all high-volume routes, departing and arriving passenger counts are balanced within a 49.5% to 50.5% margin, reflecting strong round-trip origin/destination traffic.

### C. Air Freight & Cargo Dynamics
- **International Cargo Exceeds Domestic**: Unlike passenger traffic, **international air cargo volume surpasses domestic air cargo**.
  - 2022: Domestic = 147,317 tonnes vs. International = 213,413 tonnes
  - 2023: Domestic = 168,091 tonnes vs. International = 232,332 tonnes
  - 2024: Domestic = 183,707 tonnes vs. International = 247,996 tonnes
  - 2025: Domestic = 185,154 tonnes (10 mos) vs. International = 217,857 tonnes (3 qtrs)
- **Specialized Cargo Hubs**:
  - `LEIPZIG`: 98,179 tonnes outbound from Bengaluru (0 inbound) — major DHL European air freight hub.
  - `COLOGNE`: 57,528 tonnes outbound (10,419 inbound) — UPS European hub.
  - `BANGKOK`: 89,620 tonnes inbound to Bengaluru (20,814 outbound) — heavy inbound electronic and component trade.
  - `DUBAI`: 125,429 tonnes total cargo (74,296 outbound, 51,134 inbound).

### D. Seasonality Patterns
- **Domestic Seasonality**: Shows two distinct surges:
  - **Summer Vacation Peak**: April–May.
  - **Festive / Winter Peak**: October through December (consistently exceeding 2.7M–2.9M monthly passengers in 2023–2024).
- **International Seasonality**: Strongest demand occurs in **Q4 (October–December)** every year, driven by holiday travel, international tourism, and family visits.

---

## 9. Data Limitations & Methodological Assumptions

1. **Granularity Asymmetry**:
   - Domestic records are provided on a **monthly** schedule; International records are reported on a **quarterly** schedule.
   - The analysis preserves this distinction and does not fabricate artificial monthly breakdowns for international data or artificially aggregate domestic data unnecessarily. Cross-segment comparisons are conducted strictly at annual aggregated levels.
2. **Incomplete Periods & Growth Distortions**:
   - **2024 Domestic**: Missing data for May (Month 5).
   - **2025 Domestic**: Data available only for months 1 through 10 (January–October).
   - **2025 International**: Data available only for Q1 through Q3.
   - *Methodological note*: YoY growth rates for 2024 and 2025 represent unadjusted actual sums and are clearly tagged with caution flags in all tables and charts.
3. **Typographical Artifacts in Source Data**:
   - The raw OpenCity CSV files use `"Frieght To Origin"` (misspelling of Freight). This column name is preserved internally to ensure 100% compatibility without modifying source data.
4. **Units of Measurement**:
   - Source data does not explicitly state the freight units. Domestic values are decimals and international values are integers that align with standard DGCA metric tonnes reporting. All charts and tables explicitly state `"source units (likely tonnes)"`.
5. **Carrier-Level Disaggregation**:
   - Route datasets provide city-pair aggregates rather than airline-level breakdowns. Airline fleet statistics in `carrier.csv` could not be attributed to specific Bengaluru routes and were excluded to maintain analytical validity.

---

## 10. Generated Deliverables Reference

### Visual Charts (`output/charts/`):
1. `comparative_freight_trends.png`
2. `comparative_growth_rates.png`
3. `comparative_passenger_trends.png`
4. `domestic_directional_traffic.png`
5. `domestic_freight_yearly.png`
6. `domestic_monthly_heatmap.png`
7. `domestic_monthly_trends_by_year.png`
8. `domestic_passenger_monthly_pattern.png`
9. `domestic_passenger_yearly_totals.png`
10. `domestic_top_freight_routes.png`
11. `domestic_top_routes.png`
12. `intl_directional_traffic.png`
13. `intl_freight_yearly.png`
14. `intl_passenger_yearly_totals.png`
15. `intl_quarterly_heatmap.png`
16. `intl_quarterly_trends_by_year.png`
17. `intl_top_freight_routes.png`
18. `intl_top_routes.png`
19. `passenger_domestic_vs_international.png`

### Summary Tables (`output/tables/`):
1. `busiest_route_by_year.csv`
2. `comparative_growth_rates.csv`
3. `comparative_yearly_freight_trends.csv`
4. `comparative_yearly_passenger_trends.csv`
5. `domestic_directional_traffic.csv`
6. `domestic_freight_yearly_totals.csv`
7. `domestic_monthly_traffic.csv`
8. `domestic_passenger_monthly_aggregate.csv`
9. `domestic_passenger_yearly_totals.csv`
10. `domestic_seasonal_highlights.csv`
11. `domestic_top_freight_routes.csv`
12. `domestic_top_routes.csv`
13. `granularity_documentation.csv`
14. `intl_directional_traffic.csv`
15. `intl_freight_yearly_totals.csv`
16. `intl_passenger_quarterly_aggregate.csv`
17. `intl_passenger_yearly_totals.csv`
18. `intl_quarterly_traffic.csv`
19. `intl_seasonal_highlights.csv`
20. `intl_top_freight_routes.csv`
21. `intl_top_routes.csv`
22. `passenger_domestic_vs_international.csv`

