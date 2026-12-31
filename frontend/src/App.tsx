import React from 'react';

export function App(): React.ReactElement {
  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-white to-indigo-50 flex flex-col items-center justify-center p-6">
      <div className="max-w-2xl w-full bg-white rounded-2xl shadow-sm border border-slate-200 p-8 text-center">
        <span className="inline-flex items-center px-3 py-1 rounded-full text-xs font-medium bg-indigo-50 text-indigo-700 mb-4">
          AI-Powered Career Intelligence
        </span>
        <h1 className="text-3xl font-bold tracking-tight text-slate-900 mb-3">
          AI Resume Analyzer
        </h1>
        <p className="text-slate-600 text-base leading-relaxed">
          Analyze your resume with real NLP, check ATS compatibility, match against job
          descriptions, and accelerate your career.
        </p>
      </div>
    </div>
  );
}

export default App;
