import React, { useState } from 'react';

export interface TabItem {
  id: string;
  label: string;
  content: React.ReactNode;
}

export function Tabs({ items }: { items: TabItem[] }): React.ReactElement {
  const [activeId, setActiveId] = useState(items[0]?.id || '');
  const active = items.find((i) => i.id === activeId) || items[0];

  return (
    <div className="space-y-4">
      <div className="flex border-b border-slate-200 dark:border-slate-700 gap-4">
        {items.map((item) => (
          <button
            key={item.id}
            onClick={() => setActiveId(item.id)}
            className={`pb-2 text-sm font-medium border-b-2 transition-colors ${
              item.id === active?.id
                ? 'border-indigo-600 text-indigo-600'
                : 'border-transparent text-slate-500 hover:text-slate-700'
            }`}
          >
            {item.label}
          </button>
        ))}
      </div>
      <div>{active?.content}</div>
    </div>
  );
}
