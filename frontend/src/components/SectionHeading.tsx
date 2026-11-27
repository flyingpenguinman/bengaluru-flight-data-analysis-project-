export function SectionHeading({
  id,
  number,
  title,
  subtitle,
}: {
  id?: string;
  number: string;
  title: string;
  subtitle: string;
}) {
  return (
    <div id={id} className="scroll-mt-24 border-b border-slate-200/90 pb-4">
      <div className="flex items-center gap-2.5">
        <span className="font-mono text-xs font-semibold tracking-widest text-sky-600">
          {number}
        </span>
        <span className="h-px w-6 bg-sky-500/70" />
        <span className="font-mono text-[11px] font-medium tracking-wider text-slate-400 uppercase">
          Section
        </span>
      </div>
      <h2 className="mt-1.5 font-display text-xl font-bold tracking-tight text-navy-900 sm:text-2xl">
        {title}
      </h2>
      <p className="mt-1.5 max-w-3xl text-sm leading-relaxed text-slate-600">
        {subtitle}
      </p>
    </div>
  );
}
