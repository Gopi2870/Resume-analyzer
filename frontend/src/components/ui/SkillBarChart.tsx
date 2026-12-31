import React from 'react';

export interface SkillMetric {
  name: string;
  value: number;
}

export function SkillBarChart({ items }: { items: SkillMetric[] }): React.ReactElement {
  return (
    <div className="space-y-3">
      {items.map((item) => (
        <div key={item.name} className="space-y-1">
          <div className="flex justify-between text-xs font-medium text-slate-700 dark:text-slate-300">
            <span>{item.name}</span>
            <span>{item.value}%</span>
          </div>
          <div className="w-full h-2 bg-slate-100 dark:bg-slate-800 rounded-full overflow-hidden">
            <div
              className="h-full bg-indigo-600 rounded-full transition-all duration-300"
              style={{ width: `${Math.max(0, Math.min(100, item.value))}%` }}
            />
          </div>
        </div>
      ))}
    </div>
  );
}
