import React from 'react';
import { Link } from 'react-router-dom';

export function RecruiterDashboardPage(): React.ReactElement {
  return (
    <div className="max-w-5xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold text-slate-900">Recruiter Workspace</h1>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <Link
          to="/compare"
          className="p-6 bg-white rounded-xl border border-slate-200 hover:border-indigo-300"
        >
          <h2 className="font-semibold text-slate-900 mb-1">Compare Candidates</h2>
          <p className="text-xs text-slate-600">
            Evaluate and rank multiple resumes against a single job description.
          </p>
        </Link>
        <Link
          to="/jobs"
          className="p-6 bg-white rounded-xl border border-slate-200 hover:border-indigo-300"
        >
          <h2 className="font-semibold text-slate-900 mb-1">Job Description Matcher</h2>
          <p className="text-xs text-slate-600">
            Run semantic similarity and skill-gap analysis for open roles.
          </p>
        </Link>
      </div>
    </div>
  );
}
