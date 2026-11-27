import { useEffect, useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  X,
  ChevronLeft,
  ChevronRight,
  ZoomIn,
  ZoomOut,
  AlertCircle,
  Table2,
} from 'lucide-react';
import type { ChartAsset } from '@/data/charts';

export function ChartModal({
  chart,
  charts,
  onClose,
  onSelectChart,
  onOpenTable,
}: {
  chart: ChartAsset | null;
  charts: ChartAsset[];
  onClose: () => void;
  onSelectChart: (chart: ChartAsset) => void;
  onOpenTable?: (tableId: string) => void;
}) {
  const [zoomed, setZoomed] = useState(false);

  const currentIndex = chart ? charts.findIndex((c) => c.id === chart.id) : -1;
  const hasPrev = currentIndex > 0;
  const hasNext = currentIndex >= 0 && currentIndex < charts.length - 1;

  useEffect(() => {
    setZoomed(false);
  }, [chart?.id]);

  useEffect(() => {
    if (!chart) return;

    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') {
        onClose();
      } else if (e.key === 'ArrowLeft' && hasPrev) {
        onSelectChart(charts[currentIndex - 1]);
      } else if (e.key === 'ArrowRight' && hasNext) {
        onSelectChart(charts[currentIndex + 1]);
      }
    };

    const previousOverflow = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    window.addEventListener('keydown', handleKeyDown);

    return () => {
      document.body.style.overflow = previousOverflow;
      window.removeEventListener('keydown', handleKeyDown);
    };
  }, [chart, charts, currentIndex, hasPrev, hasNext, onClose, onSelectChart]);

  return (
    <AnimatePresence>
      {chart && (
        <motion.div
          key="chart-modal-backdrop"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          transition={{ duration: 0.18 }}
          className="fixed inset-0 z-50 flex flex-col bg-navy-950/94 backdrop-blur-xs"
          role="dialog"
          aria-modal="true"
          aria-label={chart.title}
        >
          {/* Top toolbar */}
          <div className="flex items-center justify-between gap-3 border-b border-navy-800 bg-navy-950 px-4 py-3 text-white sm:px-6">
            <div className="min-w-0">
              <div className="flex items-center gap-2">
                <span className="rounded bg-navy-800 px-1.5 py-0.5 font-mono text-[11px] font-medium text-cyan-400">
                  {currentIndex + 1} / {charts.length}
                </span>
                <span className="hidden truncate font-mono text-xs text-slate-400 sm:inline">
                  output/charts/{chart.fileName}
                </span>
              </div>
              <h2 className="mt-0.5 truncate font-display text-sm font-semibold text-white sm:text-base">
                {chart.title}
              </h2>
            </div>

            <div className="flex shrink-0 items-center gap-1.5 sm:gap-2">
              <button
                type="button"
                onClick={() => setZoomed((z) => !z)}
                className="inline-flex min-h-[36px] items-center gap-1.5 rounded-lg border border-navy-700 bg-navy-900 px-2.5 py-1.5 text-xs font-medium text-slate-200 transition-colors hover:border-sky-400/60 hover:text-white sm:px-3"
                aria-label={zoomed ? 'Fit chart to screen' : 'View chart at actual size'}
              >
                {zoomed ? (
                  <>
                    <ZoomOut className="h-4 w-4" />
                    <span className="hidden sm:inline">Fit Screen</span>
                  </>
                ) : (
                  <>
                    <ZoomIn className="h-4 w-4" />
                    <span className="hidden sm:inline">Actual Size</span>
                  </>
                )}
              </button>

              <button
                type="button"
                onClick={() => hasPrev && onSelectChart(charts[currentIndex - 1])}
                disabled={!hasPrev}
                className="inline-flex h-9 w-9 items-center justify-center rounded-lg border border-navy-700 bg-navy-900 text-slate-200 transition-colors hover:border-sky-400/60 hover:text-white disabled:cursor-not-allowed disabled:opacity-35"
                aria-label="Previous chart"
              >
                <ChevronLeft className="h-4 w-4" />
              </button>

              <button
                type="button"
                onClick={() => hasNext && onSelectChart(charts[currentIndex + 1])}
                disabled={!hasNext}
                className="inline-flex h-9 w-9 items-center justify-center rounded-lg border border-navy-700 bg-navy-900 text-slate-200 transition-colors hover:border-sky-400/60 hover:text-white disabled:cursor-not-allowed disabled:opacity-35"
                aria-label="Next chart"
              >
                <ChevronRight className="h-4 w-4" />
              </button>

              <button
                type="button"
                onClick={onClose}
                className="inline-flex h-9 w-9 items-center justify-center rounded-lg border border-navy-700 bg-navy-900 text-slate-200 transition-colors hover:border-rose-400/60 hover:text-white"
                aria-label="Close full-screen chart"
              >
                <X className="h-4 w-4" />
              </button>
            </div>
          </div>

          {/* Chart canvas */}
          <div
            className="flex flex-1 items-center justify-center overflow-auto p-3 sm:p-6 lg:p-8"
            onClick={(e) => {
              if (e.target === e.currentTarget) onClose();
            }}
          >
            <motion.div
              key={chart.id}
              initial={{ opacity: 0, scale: 0.985 }}
              animate={{ opacity: 1, scale: 1 }}
              exit={{ opacity: 0, scale: 0.985 }}
              transition={{ duration: 0.18 }}
              className={`rounded-xl border border-slate-200 bg-white p-2.5 shadow-2xl sm:p-5 ${
                zoomed ? 'm-auto w-max max-w-none' : 'w-full max-w-6xl'
              }`}
            >
              <img
                src={chart.imageSrc}
                alt={chart.title}
                className={
                  zoomed
                    ? 'h-auto w-auto max-w-none'
                    : 'mx-auto max-h-[66vh] w-full object-contain'
                }
              />
            </motion.div>
          </div>

          {/* Bottom details strip */}
          <div className="border-t border-navy-800 bg-navy-950 px-4 py-3 text-slate-300 sm:px-6">
            <div className="mx-auto flex max-w-6xl flex-col gap-2.5 sm:flex-row sm:items-center sm:justify-between">
              <div className="min-w-0 space-y-1">
                <p className="text-xs leading-relaxed text-slate-300 sm:text-sm">
                  {chart.description}
                </p>
                {chart.dataNote && (
                  <p className="flex items-start gap-1.5 text-xs text-amber-300">
                    <AlertCircle className="mt-0.5 h-3.5 w-3.5 shrink-0" />
                    <span>{chart.dataNote}</span>
                  </p>
                )}
              </div>

              <div className="flex shrink-0 flex-wrap items-center gap-2">
                {onOpenTable &&
                  chart.relatedTableIds.map((tableId) => (
                    <button
                      key={tableId}
                      type="button"
                      onClick={() => {
                        onClose();
                        onOpenTable(tableId);
                      }}
                      className="inline-flex min-h-[30px] items-center gap-1.5 rounded-md border border-navy-700 bg-navy-900 px-2.5 py-1 font-mono text-xs text-cyan-400 transition-colors hover:border-cyan-400/50 hover:bg-navy-800"
                    >
                      <Table2 className="h-3.5 w-3.5" />
                      <span>{tableId}.csv</span>
                    </button>
                  ))}
                <span className="hidden items-center gap-1 rounded border border-navy-800 bg-navy-900/70 px-2 py-1 font-mono text-[10px] text-slate-400 md:inline-flex">
                  ← → Navigate · Esc Close
                </span>
              </div>
            </div>
          </div>
        </motion.div>
      )}
    </AnimatePresence>
  );
}
