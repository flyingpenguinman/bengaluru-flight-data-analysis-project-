import { memo } from 'react';
import { Maximize2, AlertCircle, Table2 } from 'lucide-react';
import type { ChartAsset } from '@/data/charts';

const DOMAIN_BADGE_MAP: Record<ChartAsset['domain'], { label: string; style: string }> = {
  comparative: {
    label: 'Comparative',
    style: 'border-sky-200 bg-sky-50 text-sky-800',
  },
  domestic: {
    label: 'Domestic',
    style: 'border-navy-700/20 bg-slate-100 text-navy-900',
  },
  international: {
    label: 'International',
    style: 'border-cyan-200 bg-cyan-50 text-cyan-900',
  },
  freight: {
    label: 'Air Freight',
    style: 'border-indigo-200 bg-indigo-50 text-indigo-900',
  },
};

export const ChartCard = memo(function ChartCard({
  chart,
  onExpand,
  onOpenTable,
  secondaryTag,
}: {
  chart: ChartAsset;
  onExpand: (chart: ChartAsset) => void;
  onOpenTable?: (tableId: string) => void;
  secondaryTag?: string;
}) {
  const badge = DOMAIN_BADGE_MAP[chart.domain];

  return (
    <article className="group flex h-full min-w-0 flex-col overflow-hidden rounded-xl border border-slate-200/90 bg-white shadow-xs transition-all duration-200 hover:border-sky-300/90 hover:shadow-[0_12px_28px_-14px_rgba(10,22,40,0.16)]">
      {/* Top metadata bar */}
      <div className="flex flex-wrap items-center justify-between gap-2 border-b border-slate-100 bg-slate-50/75 px-4 py-2.5 sm:px-5">
        <div className="flex min-w-0 flex-wrap items-center gap-2">
          <span
            className={`inline-flex items-center rounded border px-2 py-0.5 font-mono text-[11px] font-medium ${badge.style}`}
          >
            {badge.label}
          </span>
          {secondaryTag && (
            <span className="inline-flex items-center rounded border border-slate-200 bg-white px-2 py-0.5 font-mono text-[11px] text-slate-600">
              {secondaryTag}
            </span>
          )}
          <span className="hidden truncate font-mono text-[11px] text-slate-500 sm:inline">
            {chart.sourceModule}
          </span>
        </div>

        <button
          type="button"
          onClick={() => onExpand(chart)}
          className="inline-flex min-h-[30px] shrink-0 items-center gap-1.5 rounded-md border border-slate-200 bg-white px-2.5 py-1 text-xs font-medium text-navy-900 transition-colors hover:border-sky-400 hover:bg-sky-50 hover:text-sky-700 focus:outline-none focus-visible:ring-2 focus-visible:ring-sky-500"
          aria-label={`Expand ${chart.title} full-screen`}
        >
          <Maximize2 className="h-3.5 w-3.5" />
          <span>Expand</span>
        </button>
      </div>

      {/* Consistent aspect-ratio image stage prevents vertical misalignment across paired charts */}
      <button
        type="button"
        onClick={() => onExpand(chart)}
        className="relative flex aspect-[16/10] w-full cursor-zoom-in items-center justify-center border-b border-slate-100 bg-white p-3 text-left focus:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-sky-500 sm:aspect-[7/4] sm:p-5"
        aria-label={`View full-screen chart: ${chart.title}`}
      >
        <img
          src={chart.imageSrc}
          alt={chart.title}
          loading="lazy"
          decoding="async"
          className="max-h-full max-w-full rounded object-contain transition-transform duration-300 group-hover:scale-[1.01]"
        />
        <span className="pointer-events-none absolute right-3 bottom-3 rounded-md border border-slate-200/90 bg-white/95 px-2.5 py-1 font-mono text-[11px] text-slate-600 opacity-0 shadow-xs transition-opacity duration-200 group-hover:opacity-100">
          Full-screen view
        </span>
      </button>

      {/* Caption & source table attribution */}
      <div className="flex flex-1 flex-col justify-between px-4 py-4 sm:px-5 sm:py-5">
        <div>
          <h3 className="font-display text-base font-bold leading-snug text-navy-900 sm:text-[17px]">
            {chart.title}
          </h3>
          <p className="mt-1.5 text-sm leading-relaxed text-slate-600">
            {chart.description}
          </p>
        </div>

        <div className="mt-4 space-y-3 pt-1">
          {chart.dataNote && (
            <div className="flex items-start gap-2 rounded-r-lg border-l-2 border-amber-400 bg-amber-50/60 px-3 py-2 text-xs leading-relaxed text-amber-950">
              <AlertCircle className="mt-0.5 h-3.5 w-3.5 shrink-0 text-amber-600" />
              <span>{chart.dataNote}</span>
            </div>
          )}

          <div className="flex flex-wrap items-center justify-between gap-2 border-t border-slate-100 pt-3 text-xs text-slate-500">
            <span className="break-all font-mono text-[11px] text-slate-400">
              output/charts/{chart.fileName}
            </span>
            {onOpenTable && chart.relatedTableIds.length > 0 && (
              <div className="flex flex-wrap items-center gap-1.5">
                {chart.relatedTableIds.map((tableId) => (
                  <button
                    key={tableId}
                    type="button"
                    onClick={() => onOpenTable(tableId)}
                    className="inline-flex min-h-[26px] items-center gap-1 rounded border border-slate-200 bg-slate-50 px-2 py-0.5 font-mono text-[11px] text-slate-700 transition-colors hover:border-sky-300 hover:bg-sky-50 hover:text-sky-700"
                  >
                    <Table2 className="h-3 w-3 shrink-0" />
                    <span>{tableId}.csv</span>
                  </button>
                ))}
              </div>
            )}
          </div>
        </div>
      </div>
    </article>
  );
});
