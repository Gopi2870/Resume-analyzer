import React from 'react';
import { Link } from 'react-router-dom';

export function LandingPage(): React.ReactElement {
  return (
    <div className="min-h-screen bg-gradient-to-b from-slate-50 to-white">
      <header className="max-w-6xl mx-auto px-6 py-5 flex items-center justify-between">
        <span className="text-xl font-bold text-indigo-600">ResumeAI</span>
        <div className="flex items-center gap-4 text-sm">
          <Link to="/pricing" className="text-slate-600 hover:text-slate-900">
            Pricing
          </Link>
          <Link to="/login" className="text-slate-600 hover:text-slate-900">
            Sign In
          </Link>
          <Link
            to="/register"
            className="px-4 py-2 bg-indigo-600 text-white rounded-lg font-medium hover:bg-indigo-700"
          >
            Get Started
          </Link>
        </div>
      </header>
      <main className="max-w-4xl mx-auto px-6 py-20 text-center space-y-6">
        <span className="inline-block px-3 py-1 rounded-full text-xs font-medium bg-indigo-50 text-indigo-700">
          AI-Powered Resume & ATS Intelligence
        </span>
        <h1 className="text-4xl md:text-5xl font-bold tracking-tight text-slate-900">
          Optimize Your Resume with Real NLP & Explainable ATS Scoring
        </h1>
        <p className="text-lg text-slate-600 max-w-2xl mx-auto">
          Parse PDF & DOCX resumes, benchmark against job descriptions, uncover skill gaps, and
          prepare for interviews without fabricated claims.
        </p>
        <div className="flex justify-center gap-4 pt-4">
          <Link
            to="/register"
            className="px-6 py-3 bg-indigo-600 text-white rounded-xl font-medium hover:bg-indigo-700"
          >
            Analyze My Resume
          </Link>
          <Link
            to="/pricing"
            className="px-6 py-3 border border-slate-300 bg-white text-slate-700 rounded-xl font-medium hover:bg-slate-50"
          >
            View Plans
          </Link>
        </div>
      </main>
    </div>
  );
}
