import React from 'react';

export function SkillsAnalysisPage(): React.ReactElement {
  return (
    <div className="max-w-4xl mx-auto bg-white rounded-xl border border-slate-200 p-6 space-y-3">
      <h1 className="text-2xl font-bold text-slate-900">Skills Analysis</h1>
      <p className="text-sm text-slate-600">
        Select a resume from your library to inspect categorized technical skills and coverage.
      </p>
    </div>
  );
}
