import { useState, useCallback, useEffect } from 'react';
import { MotionConfig, AnimatePresence, motion } from 'framer-motion';
import { Navbar, type PageId } from '@/components/Navbar';
import { Footer } from '@/components/Footer';
import { ChartModal } from '@/components/ChartModal';
import { OverviewPage } from '@/pages/OverviewPage';
import { DomesticPage } from '@/pages/DomesticPage';
import { InternationalPage } from '@/pages/InternationalPage';
import { FreightPage } from '@/pages/FreightPage';
import { TablesPage } from '@/pages/TablesPage';
import { CHARTS, type ChartAsset } from '@/data/charts';

const VALID_PAGES = new Set<PageId>(['overview', 'domestic', 'international', 'freight', 'tables']);

function readPageFromLocation(): PageId {
  const param = new URLSearchParams(window.location.search).get('page') as PageId | null;
  return param && VALID_PAGES.has(param) ? param : 'overview';
}

export function App() {
  const [activePage, setActivePage] = useState<PageId>(readPageFromLocation);
  const [modalState, setModalState] = useState<{
    chart: ChartAsset | null;
    list: ChartAsset[];
  }>({ chart: null, list: CHARTS });
  const [focusedTableId, setFocusedTableId] = useState<string | null>(null);

  useEffect(() => {
    const onPopState = () => {
      setActivePage(readPageFromLocation());
    };
    window.addEventListener('popstate', onPopState);
    return () => window.removeEventListener('popstate', onPopState);
  }, []);

  const handleNavigate = useCallback((page: PageId) => {
    setActivePage(page);
    if (page !== 'tables') {
      setFocusedTableId(null);
    }
    const url = new URL(window.location.href);
    if (page === 'overview') {
      url.searchParams.delete('page');
    } else {
      url.searchParams.set('page', page);
    }
    url.hash = '';
    window.history.pushState({}, '', url.toString());
  }, []);

  const handleExpandChart = useCallback(
    (chart: ChartAsset, list: ChartAsset[]) => {
      setModalState({ chart, list });
    },
    []
  );

  const handleOpenTable = useCallback((tableId: string) => {
    setFocusedTableId(tableId);
    setActivePage('tables');
    const url = new URL(window.location.href);
    url.searchParams.set('page', 'tables');
    url.hash = '';
    window.history.pushState({}, '', url.toString());
  }, []);

  return (
    <MotionConfig reducedMotion="user">
      <div className="flex min-h-screen flex-col overflow-x-clip bg-slate-50 text-slate-900">
        <Navbar activePage={activePage} onNavigate={handleNavigate} />

        <main className="flex-1">
          <AnimatePresence mode="wait">
            <motion.div
              key={activePage}
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              transition={{ duration: 0.18 }}
            >
              {activePage === 'overview' && (
                <OverviewPage
                  onNavigate={handleNavigate}
                  onExpandChart={handleExpandChart}
                  onOpenTable={handleOpenTable}
                />
              )}
              {activePage === 'domestic' && (
                <DomesticPage
                  onExpandChart={handleExpandChart}
                  onOpenTable={handleOpenTable}
                  onNavigate={handleNavigate}
                />
              )}
              {activePage === 'international' && (
                <InternationalPage
                  onExpandChart={handleExpandChart}
                  onOpenTable={handleOpenTable}
                  onNavigate={handleNavigate}
                />
              )}
              {activePage === 'freight' && (
                <FreightPage
                  onExpandChart={handleExpandChart}
                  onOpenTable={handleOpenTable}
                />
              )}
              {activePage === 'tables' && (
                <TablesPage focusedTableId={focusedTableId} />
              )}
            </motion.div>
          </AnimatePresence>
        </main>

        <Footer onNavigate={handleNavigate} />

        <ChartModal
          chart={modalState.chart}
          charts={modalState.list}
          onClose={() => setModalState((prev) => ({ ...prev, chart: null }))}
          onSelectChart={(chart) => setModalState((prev) => ({ ...prev, chart }))}
          onOpenTable={handleOpenTable}
        />
      </div>
    </MotionConfig>
  );
}

export default App;
