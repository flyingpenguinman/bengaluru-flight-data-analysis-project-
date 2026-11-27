export interface SourceDatasetMeta {
  source: string;
  fileName: string;
  scope: string;
  granularity: string;
  period: string;
  includedRows: string;
}

export interface ExcludedDatasetMeta {
  fileName: string;
  source: string;
  reason: string;
}

export interface AnalysisModuleMeta {
  id: string;
  moduleNumber: string;
  title: string;
  sourceFile: string;
  description: string;
  pageTarget: 'overview' | 'domestic' | 'international' | 'freight' | 'tables';
}

export const PROJECT_INFO = {
  title: 'Bengaluru Aviation Analytics',
  subtitle: 'Kempegowda International Airport, Bengaluru (BLR) — Traffic & Aviation Data Analysis (2022–2025)',
  description:
    'An end-to-end civil aviation data analytics publication examining passenger movements, route networks, cargo flows, seasonality, and year-over-year trends for Kempegowda International Airport, Bengaluru (BLR) using verified DGCA records.',
  attribution: 'Data sourced from DGCA civil aviation records via GitHub (city.csv) and OpenCity Bengaluru repositories.',
  pythonStack: ['Python 3.11+', 'pandas', 'numpy', 'matplotlib', 'seaborn'],
  totals: {
    chartsCount: 19,
    tablesCount: 22,
    domesticRows: '3,017 rows × 10 columns',
    domesticDestinations: '97 unique destinations',
    internationalRows: '413 rows × 8 columns',
    internationalDestinations: '44 unique destinations',
    period: '2022–2025',
  },
} as const;

export const INGESTED_DATASETS: SourceDatasetMeta[] = [
  {
    source: 'GitHub',
    fileName: 'datasets/github/city.csv',
    scope: 'Domestic city pairs across India',
    granularity: 'Monthly',
    period: '2022–2023 (filtered for BLR)',
    includedRows: '1,448 rows',
  },
  {
    source: 'OpenCity',
    fileName: 'bengaluru-2024-domestic.csv',
    scope: 'Bengaluru domestic routes',
    granularity: 'Monthly',
    period: '2024 (missing May)',
    includedRows: '807 rows',
  },
  {
    source: 'OpenCity',
    fileName: 'bengaluru-2025-domestic.csv',
    scope: 'Bengaluru domestic routes',
    granularity: 'Monthly',
    period: '2025 (Jan–Oct)',
    includedRows: '762 rows',
  },
  {
    source: 'OpenCity',
    fileName: '61743e37-3596-43c6-9003-e71a01f9845f (1).csv',
    scope: 'Bengaluru international routes',
    granularity: 'Quarterly',
    period: '2022 (Q1–Q4)',
    includedRows: '96 rows',
  },
  {
    source: 'OpenCity',
    fileName: '5a825c96-aa8c-443e-b554-3ecccf175322.csv',
    scope: 'Bengaluru international routes',
    granularity: 'Quarterly',
    period: '2023 (Q1–Q4)',
    includedRows: '99 rows',
  },
  {
    source: 'OpenCity',
    fileName: 'bengaluru-2024-international.csv',
    scope: 'Bengaluru international routes',
    granularity: 'Quarterly',
    period: '2024 (Q1–Q4)',
    includedRows: '114 rows',
  },
  {
    source: 'OpenCity',
    fileName: 'bengaluru-2025-international.csv',
    scope: 'Bengaluru international routes',
    granularity: 'Quarterly',
    period: '2025 (Q1–Q3)',
    includedRows: '104 rows',
  },
];

export const EXCLUDED_DATASETS: ExcludedDatasetMeta[] = [
  {
    fileName: 'carrier.csv',
    source: 'GitHub',
    reason: 'Contains India-wide airline totals without airport-specific origin/destination breakdowns; cannot be filtered for Bengaluru.',
  },
  {
    fileName: '61743e37-3596-43c6-9003-e71a01f9845f.csv',
    source: 'OpenCity',
    reason: 'Exact byte-for-byte duplicate of 61743e37-3596-43c6-9003-e71a01f9845f (1).csv.',
  },
  {
    fileName: '36870515-ec9b-4ef6-a711-df88329c1d1d.csv',
    source: 'OpenCity',
    reason: 'Strict 38-row subset of bengaluru-2024-international.csv.',
  },
];

export const DATA_LIMITATIONS = [
  {
    title: 'Granularity Asymmetry',
    detail:
      'Domestic records are reported monthly while international records are reported quarterly. Cross-segment comparisons are conducted strictly at annual totals without fabricating sub-yearly disaggregation.',
  },
  {
    title: 'Incomplete Reporting Periods',
    detail:
      'Domestic 2024 is missing May (month 5); Domestic 2025 covers months 1–10 (Jan–Oct) only; International 2025 covers Q1–Q3 only. YoY figures for these periods carry caution flags.',
  },
  {
    title: 'Freight Measurement Units',
    detail:
      'Source datasets do not explicitly specify freight unit labels; decimal domestic and international cargo values align with standard DGCA metric tonnes reporting and are labeled "source units (likely tonnes)".',
  },
  {
    title: 'Preserved Source Schema Artifacts',
    detail:
      'Raw OpenCity CSV files spell inbound cargo as "Frieght To Origin". The pipeline preserves this exact column mapping internally alongside verified 100% overlap across 613 2024 domestic records.',
  },
] as const;

export const ANALYSIS_MODULES: AnalysisModuleMeta[] = [
  {
    id: 'passenger',
    moduleNumber: '01',
    title: 'Passenger Traffic Dynamics',
    sourceFile: 'src/passenger_analysis.py',
    description: 'Annual passenger volumes, departing vs. arriving movements, year-over-year growth, and domestic vs. international traffic share.',
    pageTarget: 'domestic',
  },
  {
    id: 'routes',
    moduleNumber: '02',
    title: 'Route & Corridor Analysis',
    sourceFile: 'src/route_analysis.py',
    description: 'Top 15 domestic and international destinations, directional symmetry on top 10 corridors, and annual busiest route tracking.',
    pageTarget: 'international',
  },
  {
    id: 'freight',
    moduleNumber: '03',
    title: 'Freight & Cargo Analysis',
    sourceFile: 'src/freight_analysis.py',
    description: 'Outbound vs. inbound air cargo flows, yearly domestic and international freight totals, and top 15 cargo destinations.',
    pageTarget: 'freight',
  },
  {
    id: 'seasonal',
    moduleNumber: '04',
    title: 'Seasonal Pattern Analysis',
    sourceFile: 'src/seasonal_analysis.py',
    description: 'Monthly heatmaps and year-over-year monthly lines for domestic routes; quarterly heatmaps and quarterly trends for international routes.',
    pageTarget: 'domestic',
  },
  {
    id: 'comparative',
    moduleNumber: '05',
    title: 'Comparative & Integrity Matrix',
    sourceFile: 'src/comparative_analysis.py',
    description: 'Cross-segment yearly passenger and freight comparisons, YoY growth rates with completeness flags, and granularity validity rules.',
    pageTarget: 'tables',
  },
];
