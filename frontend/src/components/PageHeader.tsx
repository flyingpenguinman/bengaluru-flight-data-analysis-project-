import { motion } from 'framer-motion';

export interface AnchorItem {
  id: string;
  label: string;
}

export function PageHeader({
  eyebrow,
  title,
  description,
  badges = [],
  anchors = [],
}: {
  eyebrow: string;
  title: string;
  description: string;
  badges?: string[];
  anchors?: AnchorItem[];
}) {
  return (
    <section className="relative overflow-hidden border-b border-navy-800 bg-navy-900 text-white">
      <div className="aviation-grid pointer-events-none absolute inset-0" />
      <div className="relative mx-auto max-w-7xl px-4 py-10 sm:px-6 sm:py-14 lg:px-8">
        <motion.div
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.36, ease: [0.22, 1, 0.36, 1] }}
        >
          <div className="flex flex-wrap items-center gap-2">
            <span className="inline-flex items-center rounded-md border border-cyan-400/35 bg-navy-800/90 px-2.5 py-1 font-mono text-[11px] font-semibold tracking-wider text-cyan-400 uppercase">
              {eyebrow}
            </span>
            {badges.map((badge) => (
              <span
                key={badge}
                className="inline-flex items-center rounded-md border border-navy-700/90 bg-navy-950/70 px-2.5 py-1 font-mono text-[11px] text-slate-300"
              >
                {badge}
              </span>
            ))}
          </div>

          <h1 className="mt-4 font-display text-2xl font-bold tracking-tight text-white sm:text-4xl">
            {title}
          </h1>
          <p className="mt-3 max-w-3xl text-sm leading-relaxed text-slate-300 sm:text-base">
            {description}
          </p>

          {anchors.length > 0 && (
            <div className="mt-6 flex flex-col gap-2 sm:flex-row sm:flex-wrap sm:items-center">
              <span className="font-mono text-[11px] font-medium tracking-wider text-slate-400 uppercase sm:mr-1">
                Sections
              </span>
              <div className="flex flex-wrap items-center gap-2">
                {anchors.map((anchor) => (
                  <a
                    key={anchor.id}
                    href={`#${anchor.id}`}
                    className="inline-flex min-h-[34px] items-center rounded-full border border-navy-700 bg-navy-800/85 px-3.5 py-1 text-xs font-medium text-slate-200 transition-colors hover:border-sky-400/70 hover:bg-navy-800 hover:text-cyan-400"
                  >
                    {anchor.label}
                  </a>
                ))}
              </div>
            </div>
          )}
        </motion.div>
      </div>
    </section>
  );
}
