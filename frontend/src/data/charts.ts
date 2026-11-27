import comparativeFreightImg from '@output/charts/comparative_freight_trends.png';
import comparativeGrowthImg from '@output/charts/comparative_growth_rates.png';
import comparativePassengerImg from '@output/charts/comparative_passenger_trends.png';
import passengerDomVsIntlImg from '@output/charts/passenger_domestic_vs_international.png';

import domPassengerYearlyImg from '@output/charts/domestic_passenger_yearly_totals.png';
import domPassengerMonthlyPatternImg from '@output/charts/domestic_passenger_monthly_pattern.png';
import domMonthlyHeatmapImg from '@output/charts/domestic_monthly_heatmap.png';
import domMonthlyTrendsByYearImg from '@output/charts/domestic_monthly_trends_by_year.png';
import domTopRoutesImg from '@output/charts/domestic_top_routes.png';
import domDirectionalTrafficImg from '@output/charts/domestic_directional_traffic.png';

import intlPassengerYearlyImg from '@output/charts/intl_passenger_yearly_totals.png';
import intlQuarterlyHeatmapImg from '@output/charts/intl_quarterly_heatmap.png';
import intlQuarterlyTrendsByYearImg from '@output/charts/intl_quarterly_trends_by_year.png';
import intlTopRoutesImg from '@output/charts/intl_top_routes.png';
import intlDirectionalTrafficImg from '@output/charts/intl_directional_traffic.png';

import domFreightYearlyImg from '@output/charts/domestic_freight_yearly.png';
import domTopFreightRoutesImg from '@output/charts/domestic_top_freight_routes.png';
import intlFreightYearlyImg from '@output/charts/intl_freight_yearly.png';
import intlTopFreightRoutesImg from '@output/charts/intl_top_freight_routes.png';

export type ChartDomain = 'comparative' | 'domestic' | 'international' | 'freight';

export type ChartSection =
  | 'comparative-overview'
  | 'domestic-volume'
  | 'domestic-seasonality'
  | 'domestic-corridors'
  | 'intl-volume'
  | 'intl-seasonality'
  | 'intl-corridors'
  | 'freight-domestic'
  | 'freight-international';

export interface ChartAsset {
  id: string;
  fileName: string;
  title: string;
  domain: ChartDomain;
  section: ChartSection;
  description: string;
  sourceModule: string;
  imageSrc: string;
  dataNote?: string;
  relatedTableIds: string[];
  aspectHint?: 'standard' | 'wide';
}

export const CHARTS: ChartAsset[] = [
  // ============================================================
  // COMPARATIVE & OVERVIEW (4 charts)
  // ============================================================
  {
    id: 'passenger_domestic_vs_international',
    fileName: 'passenger_domestic_vs_international.png',
    title: 'Bengaluru Passenger Traffic: Domestic vs International',
    domain: 'comparative',
    section: 'comparative-overview',
    description:
      'Grouped annual comparison of total passenger movements (departing + arriving) between domestic and international operations from 2022 to 2025, illustrating the 86%–89% domestic traffic share.',
    sourceModule: 'src/passenger_analysis.py',
    imageSrc: passengerDomVsIntlImg,
    dataNote: 'Domestic 2024 missing May; Domestic 2025 covers Jan–Oct; International 2025 covers Q1–Q3.',
    relatedTableIds: ['passenger_domestic_vs_international'],
  },
  {
    id: 'comparative_passenger_trends',
    fileName: 'comparative_passenger_trends.png',
    title: 'Bengaluru Passenger Traffic Trends: Domestic vs International',
    domain: 'comparative',
    section: 'comparative-overview',
    description:
      'Multi-year annual trajectory comparing domestic and international passenger totals at calendar-year aggregation to respect differing monthly vs. quarterly reporting schedules.',
    sourceModule: 'src/comparative_analysis.py',
    imageSrc: comparativePassengerImg,
    dataNote: '2024 Dom missing May; 2025 Dom Jan–Oct only; 2025 Intl Q1–Q3 only.',
    relatedTableIds: ['comparative_yearly_passenger_trends'],
  },
  {
    id: 'comparative_freight_trends',
    fileName: 'comparative_freight_trends.png',
    title: 'Bengaluru Freight Trends: Domestic vs International',
    domain: 'comparative',
    section: 'comparative-overview',
    description:
      'Annual air cargo trend comparing total domestic and international freight movements (source units — likely tonnes), showing international cargo consistently exceeding domestic volumes.',
    sourceModule: 'src/comparative_analysis.py',
    imageSrc: comparativeFreightImg,
    dataNote: 'Freight reported in source units (likely tonnes); incomplete periods affect 2024 domestic and 2025 totals.',
    relatedTableIds: ['comparative_yearly_freight_trends'],
  },
  {
    id: 'comparative_growth_rates',
    fileName: 'comparative_growth_rates.png',
    title: 'Year-over-Year Growth Rates: Passengers & Freight',
    domain: 'comparative',
    section: 'comparative-overview',
    description:
      'Side-by-side YoY percentage change across four indicators (Domestic Passengers, International Passengers, Domestic Freight, International Freight) for 2023, 2024, and 2025.',
    sourceModule: 'src/comparative_analysis.py',
    imageSrc: comparativeGrowthImg,
    dataNote: 'Asterisks (*) mark 2024 and 2025 where incomplete reporting periods distort full-year growth calculations.',
    relatedTableIds: ['comparative_growth_rates', 'granularity_documentation'],
  },

  // ============================================================
  // DOMESTIC AVIATION (6 charts)
  // ============================================================
  {
    id: 'domestic_passenger_yearly_totals',
    fileName: 'domestic_passenger_yearly_totals.png',
    title: 'Bengaluru Domestic Passenger Traffic by Year',
    domain: 'domestic',
    section: 'domestic-volume',
    description:
      'Annual total domestic passenger movements (departing + arriving) from 22,818,754 in 2022 to 30,038,426 in 2023 (+31.6%), reaching 31,835,620 in 11 recorded months of 2024.',
    sourceModule: 'src/passenger_analysis.py',
    imageSrc: domPassengerYearlyImg,
    dataNote: '2024 missing May (month 5); 2025 covers months 1–10 (Jan–Oct) only.',
    relatedTableIds: ['domestic_passenger_yearly_totals'],
  },
  {
    id: 'domestic_passenger_monthly_pattern',
    fileName: 'domestic_passenger_monthly_pattern.png',
    title: 'Bengaluru Domestic Passenger Traffic by Month (All Years Combined)',
    domain: 'domestic',
    section: 'domestic-volume',
    description:
      'Cumulative domestic passenger traffic aggregated by calendar month across 2022–2025. May, November, and December reflect fewer observed years due to source gaps.',
    sourceModule: 'src/passenger_analysis.py',
    imageSrc: domPassengerMonthlyPatternImg,
    dataNote: 'May excludes missing 2024 record; Nov & Dec exclude 2025 (Jan–Oct only).',
    relatedTableIds: ['domestic_passenger_monthly_aggregate'],
  },
  {
    id: 'domestic_monthly_heatmap',
    fileName: 'domestic_monthly_heatmap.png',
    title: 'Bengaluru Domestic Passenger Traffic — Monthly Heatmap',
    domain: 'domestic',
    section: 'domestic-seasonality',
    description:
      'Year × Month intensity matrix displaying exact monthly domestic passenger volumes from January 2022 through October 2025, clearly leaving missing periods blank.',
    sourceModule: 'src/seasonal_analysis.py',
    imageSrc: domMonthlyHeatmapImg,
    dataNote: 'Empty cells indicate unavailable source data: May 2024 and Nov–Dec 2025.',
    relatedTableIds: ['domestic_monthly_traffic', 'domestic_seasonal_highlights'],
    aspectHint: 'wide',
  },
  {
    id: 'domestic_monthly_trends_by_year',
    fileName: 'domestic_monthly_trends_by_year.png',
    title: 'Bengaluru Domestic Monthly Passenger Trends by Year',
    domain: 'domestic',
    section: 'domestic-seasonality',
    description:
      'Year-over-year monthly trajectory curves revealing recurring February troughs, spring/summer vacation peaks (April–May), and Q4 festive surges.',
    sourceModule: 'src/seasonal_analysis.py',
    imageSrc: domMonthlyTrendsByYearImg,
    dataNote: '2024 curve connects April directly to June (May unavailable); 2025 ends in October.',
    relatedTableIds: ['domestic_monthly_traffic', 'domestic_seasonal_highlights'],
  },
  {
    id: 'domestic_top_routes',
    fileName: 'domestic_top_routes.png',
    title: 'Top 15 Domestic Destinations from Bengaluru (All Years)',
    domain: 'domestic',
    section: 'domestic-corridors',
    description:
      'Cumulative passenger volume across the top 15 domestic city-pair corridors (2022–2025), led by Delhi (16,802,883) and Mumbai (14,613,304).',
    sourceModule: 'src/route_analysis.py',
    imageSrc: domTopRoutesImg,
    relatedTableIds: ['domestic_top_routes', 'busiest_route_by_year'],
    aspectHint: 'wide',
  },
  {
    id: 'domestic_directional_traffic',
    fileName: 'domestic_directional_traffic.png',
    title: 'Domestic Routes: Departing vs Arriving Traffic (Top 10)',
    domain: 'domestic',
    section: 'domestic-corridors',
    description:
      'Directional comparison of departing from BLR versus arriving to BLR across the 10 busiest domestic corridors, demonstrating near-symmetric round-trip demand.',
    sourceModule: 'src/route_analysis.py',
    imageSrc: domDirectionalTrafficImg,
    relatedTableIds: ['domestic_directional_traffic'],
    aspectHint: 'wide',
  },

  // ============================================================
  // INTERNATIONAL AVIATION (5 charts)
  // ============================================================
  {
    id: 'intl_passenger_yearly_totals',
    fileName: 'intl_passenger_yearly_totals.png',
    title: 'Bengaluru International Passenger Traffic by Year',
    domain: 'international',
    section: 'intl-volume',
    description:
      'Annual international passenger totals from 2,863,833 in 2022 to 4,200,675 in 2023 (+46.7%) and 5,077,997 in 2024 (+20.9%), with 4,726,912 recorded in Q1–Q3 2025.',
    sourceModule: 'src/passenger_analysis.py',
    imageSrc: intlPassengerYearlyImg,
    dataNote: '2025 covers Q1–Q3 only; 2022–2024 cover all 4 quarters.',
    relatedTableIds: ['intl_passenger_yearly_totals'],
  },
  {
    id: 'intl_quarterly_heatmap',
    fileName: 'intl_quarterly_heatmap.png',
    title: 'Bengaluru International Passenger Traffic — Quarterly Heatmap',
    domain: 'international',
    section: 'intl-seasonality',
    description:
      'Year × Quarter matrix preserving the native quarterly reporting granularity of OpenCity international datasets across 2022–2025.',
    sourceModule: 'src/seasonal_analysis.py',
    imageSrc: intlQuarterlyHeatmapImg,
    dataNote: '2025 Q4 data is unavailable (empty cell preserved).',
    relatedTableIds: ['intl_quarterly_traffic', 'intl_seasonal_highlights'],
  },
  {
    id: 'intl_quarterly_trends_by_year',
    fileName: 'intl_quarterly_trends_by_year.png',
    title: 'Bengaluru International Quarterly Passenger Trends by Year',
    domain: 'international',
    section: 'intl-seasonality',
    description:
      'Quarterly progression across each calendar year, highlighting steady quarter-over-quarter recovery in 2022 and consistent Q4 seasonal peaks in complete years (2022–2024).',
    sourceModule: 'src/seasonal_analysis.py',
    imageSrc: intlQuarterlyTrendsByYearImg,
    dataNote: '2025 line covers Q1 through Q3 only.',
    relatedTableIds: ['intl_quarterly_traffic', 'intl_passenger_quarterly_aggregate'],
  },
  {
    id: 'intl_top_routes',
    fileName: 'intl_top_routes.png',
    title: 'Top 15 International Destinations from Bengaluru (All Years)',
    domain: 'international',
    section: 'intl-corridors',
    description:
      'Cumulative passenger volume across the 15 busiest international corridors (2022–2025), led by Dubai (3,081,321) and Singapore (1,736,387) alongside Gulf, Southeast Asian, and European hubs.',
    sourceModule: 'src/route_analysis.py',
    imageSrc: intlTopRoutesImg,
    relatedTableIds: ['intl_top_routes', 'busiest_route_by_year'],
    aspectHint: 'wide',
  },
  {
    id: 'intl_directional_traffic',
    fileName: 'intl_directional_traffic.png',
    title: 'International Routes: Departing vs Arriving Traffic (Top 10)',
    domain: 'international',
    section: 'intl-corridors',
    description:
      'Departing vs. arriving passenger split for the top 10 international destinations, showing balanced two-way flows with slight net outbound volumes on Middle Eastern and European routes.',
    sourceModule: 'src/route_analysis.py',
    imageSrc: intlDirectionalTrafficImg,
    relatedTableIds: ['intl_directional_traffic'],
    aspectHint: 'wide',
  },

  // ============================================================
  // FREIGHT & CARGO ANALYTICS (4 segment charts)
  // ============================================================
  {
    id: 'domestic_freight_yearly',
    fileName: 'domestic_freight_yearly.png',
    title: 'Bengaluru Domestic Freight Traffic by Year',
    domain: 'freight',
    section: 'freight-domestic',
    description:
      'Annual outbound (from BLR) vs. inbound (to BLR) domestic air freight totals from 2022 to 2025, illustrating consistent outbound cargo surplus across every year.',
    sourceModule: 'src/freight_analysis.py',
    imageSrc: domFreightYearlyImg,
    dataNote: 'Source units (likely tonnes). 2024 missing May; 2025 covers Jan–Oct only.',
    relatedTableIds: ['domestic_freight_yearly_totals'],
  },
  {
    id: 'domestic_top_freight_routes',
    fileName: 'domestic_top_freight_routes.png',
    title: 'Top 15 Domestic Freight Routes from Bengaluru (All Years)',
    domain: 'freight',
    section: 'freight-domestic',
    description:
      'Cumulative domestic air cargo rankings led by Delhi (245,324.14 units) and Mumbai (130,368.52 units), followed by Kolkata and Chennai.',
    sourceModule: 'src/freight_analysis.py',
    imageSrc: domTopFreightRoutesImg,
    dataNote: 'Source units (likely tonnes).',
    relatedTableIds: ['domestic_top_freight_routes'],
    aspectHint: 'wide',
  },
  {
    id: 'intl_freight_yearly',
    fileName: 'intl_freight_yearly.png',
    title: 'Bengaluru International Freight Traffic by Year',
    domain: 'freight',
    section: 'freight-international',
    description:
      'Annual international outbound vs. inbound cargo movements, consistently showing strong export/outbound cargo volumes exceeding inbound freight.',
    sourceModule: 'src/freight_analysis.py',
    imageSrc: intlFreightYearlyImg,
    dataNote: 'Source units (likely tonnes). 2025 covers Q1–Q3 only.',
    relatedTableIds: ['intl_freight_yearly_totals'],
  },
  {
    id: 'intl_top_freight_routes',
    fileName: 'intl_top_freight_routes.png',
    title: 'Top 15 International Freight Routes from Bengaluru (All Years)',
    domain: 'freight',
    section: 'freight-international',
    description:
      'Top 15 international cargo corridors led by Dubai (125,429.38) and Bangkok (110,433.30), alongside dedicated European freighter hubs Leipzig and Cologne.',
    sourceModule: 'src/freight_analysis.py',
    imageSrc: intlTopFreightRoutesImg,
    dataNote: 'Source units (likely tonnes).',
    relatedTableIds: ['intl_top_freight_routes'],
    aspectHint: 'wide',
  },
];

export const CHARTS_BY_ID: Record<string, ChartAsset> = Object.fromEntries(
  CHARTS.map((c) => [c.id, c])
);
