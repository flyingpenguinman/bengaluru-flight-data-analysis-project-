import { memo, useState } from 'react';
import { Download, ChevronDown, ChevronUp, Code2 } from 'lucide-react';
import type { TableAsset } from '@/data/tables';

const NON_COMMA_INTEGER_COLS = new Set(['Year', 'Month', 'Quarter']);
const PERCENT_COLS = new Set([
  'Growth_Pct',
  'Dom_Pax_Growth',
  'Dom_Freight_Growth',
  'Intl_Pax_Growth',
  'Intl_Freight_Growth',
  'Dom_Growth_Pct',
  'Intl_Growth_Pct',
  'Total_Growth_Pct',
  'Dom_Freight_Growth_Pct',
  'Intl_Freight_Growth_Pct',
  'Domestic_Share_Pct',
  'Intl_Share_Pct',
]);

function isNumericValue(value: string): boolean {
  if (value === '') return false;
  return !Number.isNaN(Number(value)) && Number.isFinite(Number(value));
}

function formatCellValue(raw: string, header: string, showRaw: boolean): string {
  if (raw === '') return showRaw ? '' : '—';
  if (showRaw) return raw;
  if (!isNumericValue(raw)) return raw;

  const num = Number(raw);

  if (NON_COMMA_INTEGER_COLS.has(header)) {
    return String(Math.trunc(num));
  }

  if (PERCENT_COLS.has(header)) {
    return num.toLocaleString('en-US', {
      minimumFractionDigits: 2,
      maximumFractionDigits: 2,
    });
  }

  if (Number.isInteger(num)) {
    return num.toLocaleString('en-US');
  }

  return num.toLocaleString('en-US', {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  });
}

function getStatusPillClass(value: string): string | null {
  const lower = value.toLowerCase();
  if (value === 'Yes' || value === 'Valid' || value === 'Complete' || value.startsWith('Complete year')) {
    return 'bg-emerald-50 text-emerald-800 border-emerald-200';
  }
  if (value === 'Caution' || lower.includes('caution') || lower.includes('missing') || lower.includes('only')) {
    return 'bg-amber-50 text-amber-800 border-amber-200';
  }
  if (value === 'No') {
    return 'bg-rose-50 text-rose-800 border-rose-200';
  }
  return null;
}

export const DataTableCard = memo(function DataTableCard({
  table,
  highlighted = false,
}: {
  table: TableAsset;
  highlighted?: boolean;
}) {
  const [showRaw, setShowRaw] = useState(false);
  const isLongTable = table.rows.length > 16;
  const [expanded, setExpanded] = useState(!isLongTable);

  const visibleRows = expanded ? table.rows : table.rows.slice(0, 12);

  const handleDownloadCsv = () => {
    const blob = new Blob([table.rawCsv], { type: 'text/csv;charset=utf-8;' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = table.fileName;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    URL.revokeObjectURL(url);
  };

  return (
    <article
      id={`table-${table.id}`}
      className={`min-w-0 scroll-mt-24 overflow-hidden rounded-xl border bg-white shadow-xs transition-all duration-200 ${
        highlighted
          ? 'border-sky-500 ring-2 ring-sky-500/20'
          : 'border-slate-200/90 hover:border-slate-300'
      }`}
    >
      {/* Header */}
      <div className="flex flex-col gap-3 border-b border-slate-200 bg-slate-50/75 px-4 py-4 sm:flex-row sm:items-start sm:justify-between sm:px-5">
        <div className="min-w-0">
          <div className="flex flex-wrap items-center gap-2">
            <span className="max-w-full break-all rounded border border-navy-800/15 bg-white px-2 py-0.5 font-mono text-[11px] font-semibold text-navy-900">
              output/tables/{table.fileName}
            </span>
            <span className="font-mono text-[11px] text-slate-500">
              {table.rows.length} rows × {table.headers.length} cols
            </span>
            <span className="hidden font-mono text-[11px] text-slate-400 sm:inline">
              · {table.sourceModule}
            </span>
          </div>
          <h3 className="mt-2 font-display text-base font-bold text-navy-900 sm:text-lg">
            {table.title}
          </h3>
          <p className="mt-1 text-sm leading-relaxed text-slate-600">{table.description}</p>
        </div>

        <div className="flex shrink-0 flex-wrap items-center gap-2">
          <button
            type="button"
            onClick={() => setShowRaw((prev) => !prev)}
            className={`inline-flex min-h-[34px] items-center gap-1.5 rounded-md border px-3 py-1.5 font-mono text-xs font-medium transition-colors ${
              showRaw
                ? 'border-sky-400 bg-sky-50 text-sky-800'
                : 'border-slate-200 bg-white text-slate-700 hover:border-slate-300 hover:bg-slate-50'
            }`}
            title="Toggle between readable display formatting and exact raw CSV strings"
          >
            <Code2 className="h-3.5 w-3.5" />
            <span>{showRaw ? 'Exact CSV' : 'Formatted'}</span>
          </button>

          <button
            type="button"
            onClick={handleDownloadCsv}
            className="inline-flex min-h-[34px] items-center gap-1.5 rounded-md border border-slate-200 bg-white px-3 py-1.5 text-xs font-medium text-navy-900 transition-colors hover:border-sky-400 hover:bg-sky-50 hover:text-sky-700"
          >
            <Download className="h-3.5 w-3.5" />
            <span>CSV</span>
          </button>
        </div>
      </div>

      {/* Scrollable table wrapper with sticky column headers for long datasets */}
      <div className={`table-scroll overflow-x-auto ${expanded && isLongTable ? 'max-h-[520px] overflow-y-auto' : ''}`}>
        <table className="w-full border-collapse text-left text-sm">
          <thead className="sticky top-0 z-10">
            <tr className="border-b border-navy-800 bg-navy-900 text-white">
              {table.headers.map((header) => {
                const sampleNumeric = table.rows.some((r) => {
                  const idx = table.headers.indexOf(header);
                  return idx >= 0 && isNumericValue(r[idx] ?? '');
                });
                return (
                  <th
                    key={header}
                    scope="col"
                    className={`whitespace-nowrap px-4 py-2.5 font-mono text-xs font-semibold tracking-tight text-slate-100 ${
                      sampleNumeric && !NON_COMMA_INTEGER_COLS.has(header) ? 'text-right' : 'text-left'
                    }`}
                  >
                    {header}
                  </th>
                );
              })}
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-100">
            {visibleRows.map((row, rowIndex) => (
              <tr
                key={`${table.id}-row-${rowIndex}`}
                className="transition-colors even:bg-slate-50/60 hover:bg-sky-50/45"
              >
                {table.headers.map((header, colIndex) => {
                  const rawCell = row[colIndex] ?? '';
                  const formatted = formatCellValue(rawCell, header, showRaw);
                  const numeric = isNumericValue(rawCell);
                  const alignRight = numeric && !NON_COMMA_INTEGER_COLS.has(header);
                  const pillStyle = !numeric ? getStatusPillClass(rawCell) : null;

                  return (
                    <td
                      key={`${table.id}-r${rowIndex}-c${colIndex}`}
                      title={rawCell !== '' && formatted !== rawCell ? `Exact CSV: ${rawCell}` : undefined}
                      className={`px-4 py-2.5 text-xs sm:text-sm ${
                        alignRight
                          ? 'whitespace-nowrap text-right font-mono tabular-nums text-slate-800'
                          : numeric
                            ? 'whitespace-nowrap font-mono tabular-nums text-slate-800'
                            : 'text-slate-700'
                      } ${
                        header === 'Dest' || header === 'Busiest_Route' || header === 'Comparison'
                          ? 'font-medium text-navy-900'
                          : ''
                      }`}
                    >
                      {pillStyle && !showRaw ? (
                        <span
                          className={`inline-block rounded border px-2 py-0.5 text-xs font-medium ${pillStyle}`}
                        >
                          {formatted}
                        </span>
                      ) : (
                        <span className={rawCell === '' && !showRaw ? 'text-slate-400' : ''}>
                          {formatted}
                        </span>
                      )}
                    </td>
                  );
                })}
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {/* Expand/collapse footer for long time-series tables */}
      {isLongTable && (
        <div className="flex items-center justify-between border-t border-slate-100 bg-slate-50/60 px-4 py-2.5 text-xs text-slate-600 sm:px-5">
          <span>
            Showing {visibleRows.length} of {table.rows.length} rows
          </span>
          <button
            type="button"
            onClick={() => setExpanded((prev) => !prev)}
            className="inline-flex min-h-[28px] items-center gap-1 font-medium text-sky-700 transition-colors hover:text-sky-900"
          >
            {expanded ? (
              <>
                <span>Collapse rows</span>
                <ChevronUp className="h-3.5 w-3.5" />
              </>
            ) : (
              <>
                <span>Show all {table.rows.length} rows</span>
                <ChevronDown className="h-3.5 w-3.5" />
              </>
            )}
          </button>
        </div>
      )}
    </article>
  );
});
