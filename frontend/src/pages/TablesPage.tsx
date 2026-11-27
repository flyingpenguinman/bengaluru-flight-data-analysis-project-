import { useEffect } from 'react';
import { TABLES, type TableCategory } from '@/data/tables';
import { PageHeader } from '@/components/PageHeader';
import { SectionHeading } from '@/components/SectionHeading';
import { DataTableCard } from '@/components/DataTableCard';
import { FadeIn } from '@/components/MotionPrimitives';

const TABLE_GROUPS: {
  id: TableCategory;
  anchorId: string;
  number: string;
  title: string;
  subtitle: string;
}[] = [
  {
    id: 'comparative',
    anchorId: 'tables-comparative',
    number: '01',
    title: 'Comparative & Methodological Integrity Tables',
    subtitle:
      'Cross-segment passenger and freight comparisons, YoY growth rates, and granularity validity rules exported by src/passenger_analysis.py and src/comparative_analysis.py.',
  },
  {
    id: 'domestic-passenger-seasonal',
    anchorId: 'tables-dom-seasonal',
    number: '02',
    title: 'Domestic Passenger & Seasonal Tables',
    subtitle:
      'Annual domestic totals, monthly aggregates, complete 2022–2025 monthly traffic series, and annual peak/trough highlights.',
  },
  {
    id: 'domestic-routes-freight',
    anchorId: 'tables-dom-routes',
    number: '03',
    title: 'Domestic Route & Freight Tables',
    subtitle:
      'Top 15 domestic passenger routes, top 10 directional flow balance, annual domestic freight totals, and top 15 domestic cargo corridors.',
  },
  {
    id: 'intl-passenger-seasonal',
    anchorId: 'tables-intl-seasonal',
    number: '04',
    title: 'International Passenger & Seasonal Tables',
    subtitle:
      'Annual international totals, quarterly aggregates, complete 2022–2025 quarterly time series, and annual peak/trough quarter highlights.',
  },
  {
    id: 'intl-routes-freight',
    anchorId: 'tables-intl-routes',
    number: '05',
    title: 'International Route, Busiest Route & Freight Tables',
    subtitle:
      'Top 15 international passenger corridors, top 10 directional balance, annual #1 busiest route tracking, annual international freight, and top 15 international cargo hubs.',
  },
];

export function TablesPage({
  focusedTableId,
}: {
  focusedTableId: string | null;
}) {
  useEffect(() => {
    if (!focusedTableId) return;
    const el = document.getElementById(`table-${focusedTableId}`);
    if (el) {
      el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  }, [focusedTableId]);

  return (
    <div>
      <PageHeader
        eyebrow="Statistical Outputs"
        title="Analytical Data Tables"
        description="Complete archive of all 22 summary CSV tables generated in output/tables/ by the Python analytics pipeline. Original column names and exact CSV values are preserved verbatim, with optional display formatting and direct CSV export."
        badges={['22 CSV Tables', 'Exact Column Headers', 'Immutable Source Values']}
        anchors={TABLE_GROUPS.map((g) => ({
          id: g.anchorId,
          label: `${g.number} · ${g.title.replace(' Tables', '')}`,
        }))}
      />

      <div className="mx-auto max-w-7xl space-y-16 px-4 py-12 sm:px-6 sm:py-16 lg:px-8">
        {TABLE_GROUPS.map((group) => {
          const groupTables = TABLES.filter((t) => t.category === group.id);
          return (
            <section key={group.id}>
              <SectionHeading
                id={group.anchorId}
                number={group.number}
                title={`${group.title} (${groupTables.length})`}
                subtitle={group.subtitle}
              />

              <div className="mt-6 space-y-6">
                {groupTables.map((table) => (
                  <FadeIn key={table.id}>
                    <DataTableCard
                      table={table}
                      highlighted={focusedTableId === table.id}
                    />
                  </FadeIn>
                ))}
              </div>
            </section>
          );
        })}
      </div>
    </div>
  );
}
