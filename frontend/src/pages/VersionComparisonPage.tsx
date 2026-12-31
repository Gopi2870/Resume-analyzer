import React, { useState } from 'react';
import { apiRequest } from '../services/api';

interface CompareResult {
  diff: { similarity_ratio: number; added_lines: string[]; removed_lines: string[]; is_duplicate: boolean };
  ats_comparison: { before_score: number; after_score: number; overall_delta: number };
}

export function VersionComparisonPage(): React.ReactElement {
  const [oldText, setOldText] = useState('');
  const [newText, setNewText] = useState('');
  const [result, setResult] = useState<CompareResult | null>(null);

  const handleCompare = async (e: React.FormEvent) => {
    e.preventDefault();
    const res = await apiRequest<CompareResult>('/versions/compare', {
      method: 'POST',
      body: JSON.stringify({ old_text: oldText, new_text: newText }),
    });
    setResult(res);
  };

  return (
    <div className="max-w-5xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold text-slate-900">Resume Version Comparison</h1>
      <form onSubmit={handleCompare} className="bg-white rounded-xl border border-slate-200 p-6 space-y-4">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <textarea
            required
            rows={6}
            value={oldText}
            onChange={(e) => setOldText(e.target.value)}
            placeholder="Previous Resume Version..."
            className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
          />
          <textarea
            required
            rows={6}
            value={newText}
            onChange={(e) => setNewText(e.target.value)}
            placeholder="Updated Resume Version..."
            className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
          />
        </div>
        <button
          type="submit"
          className="px-4 py-2 bg-indigo-600 text-white rounded-lg text-sm font-medium hover:bg-indigo-700"
        >
          Compare Versions
        </button>
      </form>
      {result && (
        <div className="bg-white rounded-xl border border-slate-200 p-6 grid grid-cols-3 gap-4 text-center">
          <div>
            <p className="text-xs text-slate-500">Before ATS</p>
            <p className="text-2xl font-bold text-slate-700">{result.ats_comparison.before_score}%</p>
          </div>
          <div>
            <p className="text-xs text-slate-500">After ATS</p>
            <p className="text-2xl font-bold text-indigo-600">{result.ats_comparison.after_score}%</p>
          </div>
          <div>
            <p className="text-xs text-slate-500">Delta</p>
            <p className="text-2xl font-bold text-emerald-600">
              {result.ats_comparison.overall_delta >= 0 ? '+' : ''}
              {result.ats_comparison.overall_delta}%
            </p>
          </div>
        </div>
      )}
    </div>
  );
}
