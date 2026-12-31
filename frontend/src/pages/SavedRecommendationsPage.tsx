import React, { useEffect, useState } from 'react';
import { apiRequest } from '../services/api';

interface SavedRec {
  id: string;
  resume_id: string;
  category: string;
  content: string;
}

export function SavedRecommendationsPage(): React.ReactElement {
  const [items, setItems] = useState<SavedRec[]>([]);

  useEffect(() => {
    apiRequest<SavedRec[]>('/recommendations').then(setItems).catch(() => setItems([]));
  }, []);

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold text-slate-900">Saved Recommendations</h1>
      {items.length === 0 ? (
        <div className="bg-white rounded-xl border border-slate-200 p-8 text-center text-sm text-slate-600">
          No saved recommendations yet.
        </div>
      ) : (
        <div className="space-y-3">
          {items.map((item) => (
            <div key={item.id} className="bg-white rounded-xl border border-slate-200 p-4">
              <span className="text-xs font-semibold text-indigo-600 uppercase">{item.category}</span>
              <p className="text-sm text-slate-700 mt-1">{item.content}</p>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
