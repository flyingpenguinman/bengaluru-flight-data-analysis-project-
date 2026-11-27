import { ArrowRight } from 'lucide-react';
import { CHARTS, type ChartAsset } from '@/data/charts';
import { PageHeader } from '@/components/PageHeader';
import { SectionHeading } from '@/components/SectionHeading';
import { ChartCard } from '@/components/ChartCard';
import { FadeIn } from '@/components/MotionPrimitives';
import type { PageId } from '@/components/Navbar';

const INTL_CHARTS = CHARTS.filter((c) => c.domain === 'international');
const VOLUME_CHARTS = INTL_CHARTS.filter((c) => c.section === 'intl-volume');
const SEASONAL_CHARTS = INTL_CHARTS.filter((c) => c.section === 'intl-seasonality');
const CORRIDOR_CHARTS = INTL_CHARTS.filter((c) => c.section === 'intl-corridors');

export function InternationalPage({
  onExpandChart,
  onOpenTable,
  onNavigate,
}: {
  onExpandChart: (chart: ChartAsset, list: ChartAsset[]) => void;
  onOpenTable: (tableId: string) => void;
  onNavigate: (page: PageId) => void;
}) {
  return (
    <div>
      <PageHeader
        eyebrow="International Operations"
        title="International Aviation Analysis"
        description="Quarterly international route traffic for Kempegowda International Airport, Bengaluru (BLR) across 2022–2025 from OpenCity Bengaluru datasets, preserving native quarterly granularity."
        badges={['Quarterly Granularity', '413 Records', '44 Destinations', '5 Visualizations']}
        anchors={[
          { id: 'intl-volume', label: '01 · Annual Passenger Volume' },
          { id: 'intl-seasonality', label: '02 · Quarterly Seasonality' },
          { id: 'intl-corridors', label: '03 · Route Corridors & Balance' },
        ]}
      />

      <div className="mx-auto max-w-7xl space-y-16 px-4 py-12 sm:px-6 sm:py-16 lg:px-8">
        {/* Section 1: Annual Passenger Volume */}
        <section>
          <SectionHeading
            id="intl-volume"
            number="01"
            title="Annual International Passenger Volume"
            subtitle="Yearly total international passenger movements (departing + arriving) from src/passenger_analysis.py. Years 2022–2024 represent full 4-quarter years; 2025 reflects Q1–Q3 only."
          />

          <div className="mt-6 grid grid-cols-1 gap-6 lg:grid-cols-12">
            <div className="min-w-0 lg:col-span-8">
              {VOLUME_CHARTS.map((chart) => (
                <FadeIn key={chart.id}>
                  <ChartCard
                    chart={chart}
                    onExpand={(selected) => onExpandChart(selected, INTL_CHARTS)}
                    onOpenTable={onOpenTable}
                  />
                </FadeIn>
              ))}
            </div>

            <FadeIn className="min-w-0 lg:col-span-4">
              <aside className="flex h-full flex-col justify-between rounded-xl border border-slate-200/90 bg-white p-5 shadow-xs sm:p-6">
                <div>
                  <span className="inline-flex rounded border border-cyan-200 bg-cyan-50 px-2 py-0.5 font-mono text-[11px] font-medium text-cyan-900">
                    Reporting Context
                  </span>
                  <h3 className="mt-3 font-display text-base font-bold text-navy-900 sm:text-lg">
                    Quarterly Schedule & Coverage
                  </h3>
                  <p className="mt-2 text-sm leading-relaxed text-slate-600">
                    OpenCity international datasets report route volumes strictly at quarterly granularity rather than monthly intervals.
                  </p>

                  <dl className="mt-5 space-y-3 border-t border-slate-100 pt-4 text-xs sm:text-sm">
                    <div className="flex items-start justify-between gap-3">
                      <dt className="font-mono text-slate-500">2022–2024</dt>
                      <dd className="text-right font-medium text-navy-900">Complete (Q1–Q4)</dd>
                    </div>
                    <div className="flex items-start justify-between gap-3">
                      <dt className="font-mono text-slate-500">2025</dt>
                      <dd className="text-right font-medium text-amber-800">Partial (Q1–Q3 only)</dd>
                    </div>
                    <div className="flex items-start justify-between gap-3">
                      <dt className="font-mono text-slate-500">Scope</dt>
                      <dd className="text-right font-medium text-navy-900">44 destinations</dd>
                    </div>
                  </dl>
                </div>

                <button
                  type="button"
                  onClick={() => onOpenTable('intl_passenger_yearly_totals')}
                  className="mt-6 inline-flex min-h-[38px] w-full items-center justify-center gap-1.5 rounded-lg border border-slate-200 bg-slate-50 px-3.5 py-2 font-mono text-xs font-medium text-navy-900 transition-colors hover:border-sky-300 hover:bg-sky-50 hover:text-sky-700"
                >
                  <span>Inspect intl_passenger_yearly_totals.csv</span>
                  <ArrowRight className="h-3.5 w-3.5" />
                </button>
              </aside>
            </FadeIn>
          </div>
        </section>

        {/* Section 2: Quarterly Seasonality */}
        <section>
          <SectionHeading
            id="intl-seasonality"
            number="02"
            title="Seasonal Patterns (Quarterly Granularity)"
            subtitle="Quarterly heatmap and year-over-year quarterly line curves from src/seasonal_analysis.py, strictly respecting quarterly reporting without synthetic monthly splitting."
          />

          <div className="mt-6 grid grid-cols-1 gap-6 lg:grid-cols-2">
            {SEASONAL_CHARTS.map((chart) => (
              <FadeIn key={chart.id}>
                <ChartCard
                  chart={chart}
                  onExpand={(selected) => onExpandChart(selected, INTL_CHARTS)}
                  onOpenTable={onOpenTable}
                />
              </FadeIn>
            ))}
          </div>
        </section>

        {/* Section 3: Route Corridors */}
        <section>
          <SectionHeading
            id="intl-corridors"
            number="03"
            title="Route Corridors & Directional Symmetry"
            subtitle="Top 15 international destinations and departing vs. arriving comparison on the top 10 corridors from src/route_analysis.py."
          />

          <div className="mt-6 grid grid-cols-1 gap-6 lg:grid-cols-2">
            {CORRIDOR_CHARTS.map((chart) => (
              <FadeIn key={chart.id}>
                <ChartCard
                  chart={chart}
                  onExpand={(selected) => onExpandChart(selected, INTL_CHARTS)}
                  onOpenTable={onOpenTable}
                />
              </FadeIn>
            ))}
          </div>
        </section>

        {/* Cross-navigation banner */}
        <FadeIn>
          <div className="flex flex-col items-start justify-between gap-4 rounded-xl border border-slate-200 bg-white p-6 sm:flex-row sm:items-center">
            <div>
              <p className="font-mono text-xs font-semibold tracking-wider text-sky-700 uppercase">
                Related Deliverables
              </p>
              <h3 className="mt-1 font-display text-lg font-bold text-navy-900">
                International Cargo & Statistical CSV Tables
              </h3>
              <p className="mt-1 text-sm text-slate-600">
                Explore international air freight hubs (Dubai, Bangkok, Doha, Leipzig, Cologne) in Freight Analytics or inspect all quarterly CSV outputs in Data Tables.
              </p>
            </div>
            <div className="flex shrink-0 flex-wrap gap-2.5">
              <button
                type="button"
                onClick={() => {
                  onNavigate('freight');
                  window.scrollTo({ top: 0, behavior: 'smooth' });
                }}
                className="inline-flex items-center gap-1.5 rounded-lg bg-navy-900 px-4 py-2 text-xs font-semibold text-white transition-colors hover:bg-navy-800"
              >
                <span>Freight Analytics</span>
                <ArrowRight className="h-3.5 w-3.5" />
              </button>
              <button
                type="button"
                onClick={() => {
                  onNavigate('tables');
                  window.scrollTo({ top: 0, behavior: 'smooth' });
                }}
                className="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 bg-slate-50 px-4 py-2 text-xs font-semibold text-navy-900 transition-colors hover:border-sky-300 hover:bg-sky-50"
              >
                <span>All Data Tables</span>
              </button>
            </div>
          </div>
        </FadeIn>
      </div>
    </div>
  );
}
