import React, { useState } from 'react';
import { apiRequest } from '../services/api';

interface ATSResult {
  overall_score: number;
  disclaimer: string;
  dimensions: Record<string, number>;
  matched_keywords: string[];
  missing_keywords: string[];
  recommendations: string[];
}

export function ATSScoreDashboardPage(): React.ReactElement {
  const [resumeId, setResumeId] = useState('');
  const [jobDescription, setJobDescription] = useState('');
  const [result, setResult] = useState<ATSResult | null>(null);
  const [loading, setLoading] = useState(false);

  const handleScore = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!resumeId) return;
    setLoading(true);
    try {
      const data = await apiRequest<ATSResult>(`/ats/score/${resumeId}`, {
        method: 'POST',
        body: JSON.stringify({ job_description: jobDescription || null }),
      });
      setResult(data);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold text-slate-900">ATS Compatibility Score</h1>
      <form onSubmit={handleScore} className="bg-white rounded-xl border border-slate-200 p-6 space-y-4">
        <input
          type="text"
          required
          value={resumeId}
          onChange={(e) => setResumeId(e.target.value)}
          placeholder="Resume ID"
          className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
        />
        <textarea
          rows={4}
          value={jobDescription}
          onChange={(e) => setJobDescription(e.target.value)}
          placeholder="Optional: Paste target job description for keyword alignment..."
          className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
        />
        <button
          type="submit"
          disabled={loading}
          className="px-4 py-2 bg-indigo-600 text-white rounded-lg text-sm font-medium hover:bg-indigo-700"
        >
          {loading ? 'Scoring...' : 'Calculate Estimated ATS Score'}
        </button>
      </form>

      {result && (
        <div className="bg-white rounded-xl border border-slate-200 p-6 space-y-4">
          <div className="flex items-baseline justify-between">
            <span className="text-sm font-medium text-slate-600">Estimated Compatibility</span>
            <span className="text-3xl font-bold text-indigo-600">{result.overall_score}%</span>
          </div>
          <p className="text-xs text-slate-500">{result.disclaimer}</p>
          <div className="grid grid-cols-2 md:grid-cols-3 gap-3">
            {Object.entries(result.dimensions).map(([k, v]) => (
              <div key={k} className="p-3 bg-slate-50 rounded-lg border border-slate-200">
                <p className="text-xs text-slate-500 capitalize">{k.replace(/_/g, ' ')}</p>
                <p className="text-lg font-semibold text-slate-900">{v}%</p>
              </div>
            ))}
          </div>
          {result.recommendations.length > 0 && (
            <div>
              <h2 className="text-sm font-semibold text-slate-900 mb-2">Recommendations</h2>
              <ul className="list-disc pl-5 text-sm text-slate-700 space-y-1">
                {result.recommendations.map((rec, i) => (
                  <li key={i}>{rec}</li>
                ))}
              </ul>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
