import React from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';

export function DashboardPage(): React.ReactElement {
  const { user } = useAuth();

  return (
    <div className="max-w-5xl mx-auto space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">
          Welcome, {user?.full_name || 'Candidate'}
        </h1>
        <p className="text-sm text-slate-600">
          Upload a resume to run NLP extraction, ATS compatibility scoring, and job matching.
        </p>
      </div>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <Link
          to="/resumes/upload"
          className="p-6 bg-white rounded-xl border border-slate-200 hover:border-indigo-300 transition-colors"
        >
          <h2 className="font-semibold text-slate-900 mb-1">Upload Resume</h2>
          <p className="text-xs text-slate-600">PDF, DOCX, or TXT parsing with NLP.</p>
        </Link>
        <Link
          to="/ats"
          className="p-6 bg-white rounded-xl border border-slate-200 hover:border-indigo-300 transition-colors"
        >
          <h2 className="font-semibold text-slate-900 mb-1">ATS Score</h2>
          <p className="text-xs text-slate-600">Estimated compatibility & keyword analysis.</p>
        </Link>
        <Link
          to="/jobs"
          className="p-6 bg-white rounded-xl border border-slate-200 hover:border-indigo-300 transition-colors"
        >
          <h2 className="font-semibold text-slate-900 mb-1">Job Matching</h2>
          <p className="text-xs text-slate-600">Compare your resume against target roles.</p>
        </Link>
      </div>
    </div>
  );
}
