import busiestRouteByYearRaw from '@output/tables/busiest_route_by_year.csv?raw';
import comparativeGrowthRatesRaw from '@output/tables/comparative_growth_rates.csv?raw';
import comparativeYearlyFreightTrendsRaw from '@output/tables/comparative_yearly_freight_trends.csv?raw';
import comparativeYearlyPassengerTrendsRaw from '@output/tables/comparative_yearly_passenger_trends.csv?raw';
import domesticDirectionalTrafficRaw from '@output/tables/domestic_directional_traffic.csv?raw';
import domesticFreightYearlyTotalsRaw from '@output/tables/domestic_freight_yearly_totals.csv?raw';
import domesticMonthlyTrafficRaw from '@output/tables/domestic_monthly_traffic.csv?raw';
import domesticPassengerMonthlyAggregateRaw from '@output/tables/domestic_passenger_monthly_aggregate.csv?raw';
import domesticPassengerYearlyTotalsRaw from '@output/tables/domestic_passenger_yearly_totals.csv?raw';
import domesticSeasonalHighlightsRaw from '@output/tables/domestic_seasonal_highlights.csv?raw';
import domesticTopFreightRoutesRaw from '@output/tables/domestic_top_freight_routes.csv?raw';
import domesticTopRoutesRaw from '@output/tables/domestic_top_routes.csv?raw';
import granularityDocumentationRaw from '@output/tables/granularity_documentation.csv?raw';
import intlDirectionalTrafficRaw from '@output/tables/intl_directional_traffic.csv?raw';
import intlFreightYearlyTotalsRaw from '@output/tables/intl_freight_yearly_totals.csv?raw';
import intlPassengerQuarterlyAggregateRaw from '@output/tables/intl_passenger_quarterly_aggregate.csv?raw';
import intlPassengerYearlyTotalsRaw from '@output/tables/intl_passenger_yearly_totals.csv?raw';
import intlQuarterlyTrafficRaw from '@output/tables/intl_quarterly_traffic.csv?raw';
import intlSeasonalHighlightsRaw from '@output/tables/intl_seasonal_highlights.csv?raw';
import intlTopFreightRoutesRaw from '@output/tables/intl_top_freight_routes.csv?raw';
import intlTopRoutesRaw from '@output/tables/intl_top_routes.csv?raw';
import passengerDomesticVsInternationalRaw from '@output/tables/passenger_domestic_vs_international.csv?raw';

export type TableCategory =
  | 'comparative'
  | 'domestic-passenger-seasonal'
  | 'domestic-routes-freight'
  | 'intl-passenger-seasonal'
  | 'intl-routes-freight';

export interface TableAsset {
  id: string;
  fileName: string;
  title: string;
  category: TableCategory;
  sourceModule: string;
  description: string;
  rawCsv: string;
  headers: string[];
  rows: string[][];
  isFreightTable?: boolean;
}

/**
 * Quote-aware RFC 4180 CSV parser preserving exact column headers and exact cell strings.
 */
export function parseCsvExact(csvText: string): { headers: string[]; rows: string[][] } {
  const normalized = csvText.replace(/^\uFEFF/, '').replace(/\r\n/g, '\n').replace(/\r/g, '\n');
  const records: string[][] = [];
  let currentField = '';
  let currentRow: string[] = [];
  let inQuotes = false;

  for (let i = 0; i < normalized.length; i++) {
    const ch = normalized[i];
    if (inQuotes) {
      if (ch === '"') {
        if (normalized[i + 1] === '"') {
          currentField += '"';
          i++;
        } else {
          inQuotes = false;
        }
      } else {
        currentField += ch;
      }
    } else if (ch === '"') {
      inQuotes = true;
    } else if (ch === ',') {
      currentRow.push(currentField);
      currentField = '';
    } else if (ch === '\n') {
      currentRow.push(currentField);
      if (currentRow.some((cell) => cell !== '')) {
        records.push(currentRow);
      }
      currentRow = [];
      currentField = '';
    } else {
      currentField += ch;
    }
  }

  if (currentField !== '' || currentRow.length > 0) {
    currentRow.push(currentField);
    if (currentRow.some((cell) => cell !== '')) {
      records.push(currentRow);
    }
  }

  if (records.length === 0) {
    return { headers: [], rows: [] };
  }

  const [headers, ...rows] = records;
  return { headers, rows };
}

function createTableAsset(
  meta: Omit<TableAsset, 'headers' | 'rows'>
): TableAsset {
  const parsed = parseCsvExact(meta.rawCsv);
  return {
    ...meta,
    headers: parsed.headers,
    rows: parsed.rows,
  };
}

export const TABLES: TableAsset[] = [
  // 1. Comparative & Integrity Tables (5)
  createTableAsset({
    id: 'passenger_domestic_vs_international',
    fileName: 'passenger_domestic_vs_international.csv',
    title: 'Domestic vs International Passenger Share (Annual)',
    category: 'comparative',
    sourceModule: 'src/passenger_analysis.py',
    description: 'Annual departing, arriving, total passenger counts and proportional traffic shares (%) across both segments.',
    rawCsv: passengerDomesticVsInternationalRaw,
  }),
  createTableAsset({
    id: 'comparative_yearly_passenger_trends',
    fileName: 'comparative_yearly_passenger_trends.csv',
    title: 'Comparative Yearly Passenger Trends',
    category: 'comparative',
    sourceModule: 'src/comparative_analysis.py',
    description: 'Annual domestic, international, and combined passenger totals with year-over-year percentage changes and completeness flags.',
    rawCsv: comparativeYearlyPassengerTrendsRaw,
  }),
  createTableAsset({
    id: 'comparative_yearly_freight_trends',
    fileName: 'comparative_yearly_freight_trends.csv',
    title: 'Comparative Yearly Freight Trends',
    category: 'comparative',
    sourceModule: 'src/comparative_analysis.py',
    description: 'Annual domestic and international air freight volumes (source units — likely tonnes) and YoY growth rates.',
    rawCsv: comparativeYearlyFreightTrendsRaw,
    isFreightTable: true,
  }),
  createTableAsset({
    id: 'comparative_growth_rates',
    fileName: 'comparative_growth_rates.csv',
    title: 'Cross-Segment Year-over-Year Growth Matrix',
    category: 'comparative',
    sourceModule: 'src/comparative_analysis.py',
    description: 'Combined YoY percentage growth matrix for passengers and freight with analytical validity tags.',
    rawCsv: comparativeGrowthRatesRaw,
  }),
  createTableAsset({
    id: 'granularity_documentation',
    fileName: 'granularity_documentation.csv',
    title: 'Data Granularity & Comparison Validity Rules',
    category: 'comparative',
    sourceModule: 'src/comparative_analysis.py',
    description: 'Methodological rules governing valid vs. invalid comparisons across monthly domestic and quarterly international datasets.',
    rawCsv: granularityDocumentationRaw,
  }),

  // 2. Domestic Passenger & Seasonal Tables (4)
  createTableAsset({
    id: 'domestic_passenger_yearly_totals',
    fileName: 'domestic_passenger_yearly_totals.csv',
    title: 'Domestic Passenger Yearly Totals',
    category: 'domestic-passenger-seasonal',
    sourceModule: 'src/passenger_analysis.py',
    description: 'Annual domestic departing, arriving, and total passengers with YoY growth and reporting period completeness notes.',
    rawCsv: domesticPassengerYearlyTotalsRaw,
  }),
  createTableAsset({
    id: 'domestic_passenger_monthly_aggregate',
    fileName: 'domestic_passenger_monthly_aggregate.csv',
    title: 'Domestic Passenger Monthly Aggregate (All Years)',
    category: 'domestic-passenger-seasonal',
    sourceModule: 'src/passenger_analysis.py',
    description: 'Cumulative domestic departing, arriving, and total passengers summed by calendar month across 2022–2025.',
    rawCsv: domesticPassengerMonthlyAggregateRaw,
  }),
  createTableAsset({
    id: 'domestic_monthly_traffic',
    fileName: 'domestic_monthly_traffic.csv',
    title: 'Domestic Monthly Traffic Time Series (2022–2025)',
    category: 'domestic-passenger-seasonal',
    sourceModule: 'src/seasonal_analysis.py',
    description: 'Complete monthly domestic passenger time series (45 observed month records) powering the domestic seasonal heatmap and trend lines.',
    rawCsv: domesticMonthlyTrafficRaw,
  }),
  createTableAsset({
    id: 'domestic_seasonal_highlights',
    fileName: 'domestic_seasonal_highlights.csv',
    title: 'Domestic Seasonal Highlights by Year',
    category: 'domestic-passenger-seasonal',
    sourceModule: 'src/seasonal_analysis.py',
    description: 'Busiest and quietest observed domestic travel months and exact passenger volumes for each year.',
    rawCsv: domesticSeasonalHighlightsRaw,
  }),

  // 3. Domestic Route & Freight Tables (4)
  createTableAsset({
    id: 'domestic_top_routes',
    fileName: 'domestic_top_routes.csv',
    title: 'Top 15 Domestic Routes (Cumulative)',
    category: 'domestic-routes-freight',
    sourceModule: 'src/route_analysis.py',
    description: 'Cumulative 2022–2025 departing, arriving, and total passenger movements across Bengaluru’s top 15 domestic destinations.',
    rawCsv: domesticTopRoutesRaw,
  }),
  createTableAsset({
    id: 'domestic_directional_traffic',
    fileName: 'domestic_directional_traffic.csv',
    title: 'Domestic Top 10 Directional Traffic Balance',
    category: 'domestic-routes-freight',
    sourceModule: 'src/route_analysis.py',
    description: 'Net directional passenger flow (Departing minus Arriving) across Bengaluru’s top 10 domestic city pairs.',
    rawCsv: domesticDirectionalTrafficRaw,
  }),
  createTableAsset({
    id: 'domestic_freight_yearly_totals',
    fileName: 'domestic_freight_yearly_totals.csv',
    title: 'Domestic Freight Yearly Totals',
    category: 'domestic-routes-freight',
    sourceModule: 'src/freight_analysis.py',
    description: 'Annual outbound, inbound, and total domestic air freight (source units — likely tonnes) with YoY growth and data completeness notes.',
    rawCsv: domesticFreightYearlyTotalsRaw,
    isFreightTable: true,
  }),
  createTableAsset({
    id: 'domestic_top_freight_routes',
    fileName: 'domestic_top_freight_routes.csv',
    title: 'Top 15 Domestic Freight Corridors',
    category: 'domestic-routes-freight',
    sourceModule: 'src/freight_analysis.py',
    description: 'Cumulative outbound, inbound, and total domestic cargo volumes across the top 15 domestic destinations.',
    rawCsv: domesticTopFreightRoutesRaw,
    isFreightTable: true,
  }),

  // 4. International Passenger & Seasonal Tables (4)
  createTableAsset({
    id: 'intl_passenger_yearly_totals',
    fileName: 'intl_passenger_yearly_totals.csv',
    title: 'International Passenger Yearly Totals',
    category: 'intl-passenger-seasonal',
    sourceModule: 'src/passenger_analysis.py',
    description: 'Annual international departing, arriving, and total passengers with YoY growth and quarter coverage notes.',
    rawCsv: intlPassengerYearlyTotalsRaw,
  }),
  createTableAsset({
    id: 'intl_passenger_quarterly_aggregate',
    fileName: 'intl_passenger_quarterly_aggregate.csv',
    title: 'International Passenger Quarterly Aggregate (All Years)',
    category: 'intl-passenger-seasonal',
    sourceModule: 'src/passenger_analysis.py',
    description: 'Cumulative international departing, arriving, and total passengers aggregated by calendar quarter.',
    rawCsv: intlPassengerQuarterlyAggregateRaw,
  }),
  createTableAsset({
    id: 'intl_quarterly_traffic',
    fileName: 'intl_quarterly_traffic.csv',
    title: 'International Quarterly Traffic Time Series (2022–2025)',
    category: 'intl-passenger-seasonal',
    sourceModule: 'src/seasonal_analysis.py',
    description: 'Quarter-by-quarter international passenger traffic (15 observed quarters from 2022 Q1 through 2025 Q3).',
    rawCsv: intlQuarterlyTrafficRaw,
  }),
  createTableAsset({
    id: 'intl_seasonal_highlights',
    fileName: 'intl_seasonal_highlights.csv',
    title: 'International Seasonal Highlights by Year',
    category: 'intl-passenger-seasonal',
    sourceModule: 'src/seasonal_analysis.py',
    description: 'Peak and lowest observed international passenger quarters for each year.',
    rawCsv: intlSeasonalHighlightsRaw,
  }),

  // 5. International Route, Busiest Route & Freight Tables (5)
  createTableAsset({
    id: 'intl_top_routes',
    fileName: 'intl_top_routes.csv',
    title: 'Top 15 International Routes (Cumulative)',
    category: 'intl-routes-freight',
    sourceModule: 'src/route_analysis.py',
    description: 'Cumulative 2022–2025 departing, arriving, and total passengers across Bengaluru’s top 15 international destinations.',
    rawCsv: intlTopRoutesRaw,
  }),
  createTableAsset({
    id: 'intl_directional_traffic',
    fileName: 'intl_directional_traffic.csv',
    title: 'International Top 10 Directional Traffic Balance',
    category: 'intl-routes-freight',
    sourceModule: 'src/route_analysis.py',
    description: 'Net directional passenger balance (Departing minus Arriving) for the 10 busiest international corridors.',
    rawCsv: intlDirectionalTrafficRaw,
  }),
  createTableAsset({
    id: 'busiest_route_by_year',
    fileName: 'busiest_route_by_year.csv',
    title: 'Single Busiest Route by Year (Domestic & International)',
    category: 'intl-routes-freight',
    sourceModule: 'src/route_analysis.py',
    description: 'Annual #1 passenger corridor from Bengaluru for both domestic (Delhi) and international (Dubai) segments across 2022–2025.',
    rawCsv: busiestRouteByYearRaw,
  }),
  createTableAsset({
    id: 'intl_freight_yearly_totals',
    fileName: 'intl_freight_yearly_totals.csv',
    title: 'International Freight Yearly Totals',
    category: 'intl-routes-freight',
    sourceModule: 'src/freight_analysis.py',
    description: 'Annual outbound, inbound, and total international air cargo (source units — likely tonnes) with YoY growth.',
    rawCsv: intlFreightYearlyTotalsRaw,
    isFreightTable: true,
  }),
  createTableAsset({
    id: 'intl_top_freight_routes',
    fileName: 'intl_top_freight_routes.csv',
    title: 'Top 15 International Freight Corridors',
    category: 'intl-routes-freight',
    sourceModule: 'src/freight_analysis.py',
    description: 'Cumulative outbound, inbound, and total international freight across top global cargo destinations.',
    rawCsv: intlTopFreightRoutesRaw,
    isFreightTable: true,
  }),
];

export const TABLES_BY_ID: Record<string, TableAsset> = Object.fromEntries(
  TABLES.map((t) => [t.id, t])
);

export const FREIGHT_TABLES = TABLES.filter((t) => t.isFreightTable);
