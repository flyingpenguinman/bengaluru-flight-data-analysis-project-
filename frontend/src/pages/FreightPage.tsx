import { Info } from 'lucide-react';
import { CHARTS, CHARTS_BY_ID, type ChartAsset } from '@/data/charts';
import { FREIGHT_TABLES } from '@/data/tables';
import { PageHeader } from '@/components/PageHeader';
import { SectionHeading } from '@/components/SectionHeading';
import { ChartCard } from '@/components/ChartCard';
import { DataTableCard } from '@/components/DataTableCard';
import { FadeIn } from '@/components/MotionPrimitives';

const FREIGHT_DOMESTIC_CHARTS = CHARTS.filter((c) => c.section === 'freight-domestic');
const FREIGHT_INTL_CHARTS = CHARTS.filter((c) => c.section === 'freight-international');
const COMPARATIVE_FREIGHT_CHART = CHARTS_BY_ID['comparative_freight_trends'];

const FREIGHT_MODAL_LIST: ChartAsset[] = [
  ...FREIGHT_DOMESTIC_CHARTS,
  ...FREIGHT_INTL_CHARTS,
  COMPARATIVE_FREIGHT_CHART,
];

export function FreightPage({
  onExpandChart,
  onOpenTable,
}: {
  onExpandChart: (chart: ChartAsset, list: ChartAsset[]) => void;
  onOpenTable: (tableId: string) => void;
}) {
  return (
    <div>
      <PageHeader
        eyebrow="Air Cargo & Freight"
        title="Freight Analytics"
        description="Domestic and international air cargo volumes, outbound vs. inbound trade balances, and top freight corridors from Bengaluru (BLR) produced by src/freight_analysis.py and src/comparative_analysis.py."
        badges={[
          '4 Segment Charts',
          '1 Cross-Segment Trend',
          '5 Freight CSV Tables',
          'Source Units (Likely Tonnes)',
        ]}
        anchors={[
          { id: 'freight-domestic', label: '01 · Domestic Air Freight' },
          { id: 'freight-international', label: '02 · International Air Freight' },
          { id: 'freight-comparison', label: '03 · Cross-Segment Comparison' },
          { id: 'freight-tables', label: '04 · Freight Data Tables' },
        ]}
      />

      <div className="mx-auto max-w-7xl space-y-16 px-4 py-12 sm:px-6 sm:py-16 lg:px-8">
        {/* Source Unit Attribution Callout */}
        <FadeIn>
          <div className="flex items-start gap-3 rounded-xl border border-sky-200 bg-sky-50/70 px-5 py-4 text-sm text-navy-900">
            <Info className="mt-0.5 h-5 w-5 shrink-0 text-sky-700" />
            <div className="space-y-1">
              <p className="font-semibold">Freight Measurement & Schema Note</p>
              <p className="text-xs leading-relaxed text-slate-700 sm:text-sm">
                Source CSV files do not state cargo units explicitly; observed values align with DGCA metric tonnes reporting and are labeled <span className="font-mono font-medium">&ldquo;source units (likely tonnes)&rdquo;</span> across all outputs. Raw OpenCity inbound freight column <span className="font-mono">&ldquo;Frieght To Origin&rdquo;</span> is preserved unchanged internally. International datasets do not include mail columns.
              </p>
            </div>
          </div>
        </FadeIn>

        {/* Section 1: Domestic Air Freight */}
        <section>
          <SectionHeading
            id="freight-domestic"
            number="01"
            title="Domestic Air Freight"
            subtitle="Annual outbound vs. inbound domestic cargo volumes and top 15 domestic freight corridors from src/freight_analysis.py."
          />

          <div className="mt-6 grid grid-cols-1 gap-6 lg:grid-cols-2">
            {FREIGHT_DOMESTIC_CHARTS.map((chart) => (
              <FadeIn key={chart.id}>
                <ChartCard
                  chart={chart}
                  onExpand={(selected) => onExpandChart(selected, FREIGHT_MODAL_LIST)}
                  onOpenTable={onOpenTable}
                />
              </FadeIn>
            ))}
          </div>
        </section>

        {/* Section 2: International Air Freight */}
        <section>
          <SectionHeading
            id="freight-international"
            number="02"
            title="International Air Freight"
            subtitle="Annual outbound vs. inbound international cargo flows and top 15 international cargo corridors, including dedicated freighter hubs such as Leipzig and Cologne."
          />

          <div className="mt-6 grid grid-cols-1 gap-6 lg:grid-cols-2">
            {FREIGHT_INTL_CHARTS.map((chart) => (
              <FadeIn key={chart.id}>
                <ChartCard
                  chart={chart}
                  onExpand={(selected) => onExpandChart(selected, FREIGHT_MODAL_LIST)}
                  onOpenTable={onOpenTable}
                />
              </FadeIn>
            ))}
          </div>
        </section>

        {/* Section 3: Cross-Segment Freight Trend */}
        <section>
          <SectionHeading
            id="freight-comparison"
            number="03"
            title="Domestic vs International Freight Comparison"
            subtitle="Shared comparative trend figure from src/comparative_analysis.py (also featured on Overview) showing international cargo consistently surpassing domestic freight."
          />

          <div className="mt-6 grid grid-cols-1 gap-6 lg:grid-cols-12">
            <FadeIn className="min-w-0 lg:col-span-8">
              <ChartCard
                chart={COMPARATIVE_FREIGHT_CHART}
                secondaryTag="Shared with Overview"
                onExpand={(selected) => onExpandChart(selected, FREIGHT_MODAL_LIST)}
                onOpenTable={onOpenTable}
              />
            </FadeIn>

            <FadeIn className="min-w-0 lg:col-span-4">
              <aside className="flex h-full flex-col justify-between rounded-xl border border-slate-200/90 bg-white p-5 shadow-xs sm:p-6">
                <div>
                  <span className="inline-flex rounded border border-sky-200 bg-sky-50 px-2 py-0.5 font-mono text-[11px] font-medium text-sky-800">
                    Granularity Alignment
                  </span>
                  <h3 className="mt-3 font-display text-base font-bold text-navy-900 sm:text-lg">
                    Annual Freight Comparison Basis
                  </h3>
                  <p className="mt-2 text-sm leading-relaxed text-slate-600">
                    Cross-segment cargo comparison aggregates monthly domestic and quarterly international records strictly at full calendar years.
                  </p>

                  <dl className="mt-5 space-y-3 border-t border-slate-100 pt-4 text-xs sm:text-sm">
                    <div className="flex items-start justify-between gap-3">
                      <dt className="font-mono text-slate-500">Units</dt>
                      <dd className="text-right font-medium text-navy-900">Source units (likely tonnes)</dd>
                    </div>
                    <div className="flex items-start justify-between gap-3">
                      <dt className="font-mono text-slate-500">2024 Dom</dt>
                      <dd className="text-right font-medium text-amber-800">Missing May (month 5)</dd>
                    </div>
                    <div className="flex items-start justify-between gap-3">
                      <dt className="font-mono text-slate-500">2025</dt>
                      <dd className="text-right font-medium text-amber-800">Dom Jan–Oct · Intl Q1–Q3</dd>
                    </div>
                  </dl>
                </div>

                <button
                  type="button"
                  onClick={() => onOpenTable('comparative_yearly_freight_trends')}
                  className="mt-6 inline-flex min-h-[38px] w-full items-center justify-center rounded-lg border border-slate-200 bg-slate-50 px-3.5 py-2 font-mono text-xs font-medium text-navy-900 transition-colors hover:border-sky-300 hover:bg-sky-50 hover:text-sky-700"
                >
                  Inspect comparative_yearly_freight_trends.csv
                </button>
              </aside>
            </FadeIn>
          </div>
        </section>

        {/* Section 4: Freight Analytical Tables */}
        <section>
          <SectionHeading
            id="freight-tables"
            number="04"
            title="Freight Analytical Tables"
            subtitle="All 5 freight-related CSV outputs from output/tables/, preserving exact column names and values."
          />

          <div className="mt-6 space-y-6">
            {FREIGHT_TABLES.map((table) => (
              <FadeIn key={table.id}>
                <DataTableCard table={table} />
              </FadeIn>
            ))}
          </div>
        </section>
      </div>
    </div>
  );
}
