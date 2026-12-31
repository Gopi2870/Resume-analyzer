import React, { useState } from 'react';

export function JobDescriptionAnalyzerPage(): React.ReactElement {
  const [jdText, setJdText] = useState('');
  const [keywords, setKeywords] = useState<string[]>([]);

  const handleAnalyze = (e: React.FormEvent) => {
    e.preventDefault();
    const tokens = Array.from(
      new Set(
        jdText
          .split(/\W+/)
          .filter((w) => w.length >= 3)
          .slice(0, 20)
      )
    );
    setKeywords(tokens);
  };

  return (
    <div className="max-w-3xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold text-slate-900">Job Description Analyzer</h1>
      <form onSubmit={handleAnalyze} className="bg-white rounded-xl border border-slate-200 p-6 space-y-4">
        <textarea
          rows={6}
          required
          value={jdText}
          onChange={(e) => setJdText(e.target.value)}
          placeholder="Paste a job description to extract key requirements..."
          className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
        />
        <button
          type="submit"
          className="px-4 py-2 bg-indigo-600 text-white rounded-lg text-sm font-medium hover:bg-indigo-700"
        >
          Extract Requirements
        </button>
      </form>
      {keywords.length > 0 && (
        <div className="bg-white rounded-xl border border-slate-200 p-6">
          <h2 className="text-sm font-semibold text-slate-900 mb-3">Detected Key Terms</h2>
          <div className="flex flex-wrap gap-2">
            {keywords.map((kw) => (
              <span key={kw} className="px-2.5 py-1 rounded-full text-xs bg-indigo-50 text-indigo-700">
                {kw}
              </span>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
