import React from 'react';

export function NotificationCenter({ items = [] }: { items?: string[] }): React.ReactElement {
  return (
    <div className="bg-white rounded-xl border border-slate-200 p-4 text-sm">
      <h2 className="font-semibold text-slate-900 mb-2">Notifications</h2>
      {items.length === 0 ? (
        <p className="text-slate-500 text-xs">You are all caught up.</p>
      ) : (
        <ul className="space-y-1 text-slate-700">
          {items.map((msg, idx) => (
            <li key={idx}>• {msg}</li>
          ))}
        </ul>
      )}
    </div>
  );
}
