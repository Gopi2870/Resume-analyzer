import React from 'react';

export function ScoreGauge({
  score,
  label = 'Estimated Score',
}: {
  score: number;
  label?: string;
}): React.ReactElement {
  const clamped = Math.max(0, Math.min(100, score));
  const color =
    clamped >= 75 ? 'text-emerald-600' : clamped >= 50 ? 'text-amber-600' : 'text-rose-600';

  return (
    <div className="flex flex-col items-center justify-center p-4 bg-white dark:bg-slate-900 rounded-xl border border-slate-200 dark:border-slate-700">
      <div className={`text-3xl font-bold transition-all duration-500 ${color}`}>
        {clamped.toFixed(1)}%
      </div>
      <div className="w-full h-2 bg-slate-100 dark:bg-slate-800 rounded-full mt-3 overflow-hidden">
        <div
          className="h-full bg-indigo-600 transition-all duration-500"
          style={{ width: `${clamped}%` }}
        />
      </div>
      <span className="text-xs text-slate-500 mt-2">{label}</span>
    </div>
  );
}
