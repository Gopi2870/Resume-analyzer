import React, { useEffect, useState } from 'react';
import { apiRequest } from '../services/api';

interface HistoryItem {
  id: string;
  resume_id: string;
  overall_score: number;
  created_at: string;
}

export function AnalysisHistoryPage(): React.ReactElement {
  const [items, setItems] = useState<HistoryItem[]>([]);

  useEffect(() => {
    apiRequest<HistoryItem[]>('/analytics/ats-history').then(setItems).catch(() => setItems([]));
  }, []);

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold text-slate-900">Analysis History</h1>
      {items.length === 0 ? (
        <div className="bg-white rounded-xl border border-slate-200 p-8 text-center text-sm text-slate-600">
          No ATS analysis runs recorded yet.
        </div>
      ) : (
        <div className="bg-white rounded-xl border border-slate-200 divide-y divide-slate-100">
          {items.map((item) => (
            <div key={item.id} className="p-4 flex items-center justify-between text-sm">
              <span className="text-slate-700">Resume {item.resume_id}</span>
              <span className="font-semibold text-indigo-600">{item.overall_score}%</span>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
