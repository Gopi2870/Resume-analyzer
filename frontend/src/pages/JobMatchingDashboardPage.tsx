import React, { useState } from 'react';
import { apiRequest } from '../services/api';

interface JobMatchResult {
  title: string;
  similarity_score: number;
  skill_coverage: number;
  matched_skills: string[];
  missing_skills: string[];
  disclaimer: string;
}

export function JobMatchingDashboardPage(): React.ReactElement {
  const [resumeId, setResumeId] = useState('');
  const [title, setTitle] = useState('Backend Developer');
  const [jd, setJd] = useState('');
  const [result, setResult] = useState<JobMatchResult | null>(null);

  const handleMatch = async (e: React.FormEvent) => {
    e.preventDefault();
    const data = await apiRequest<JobMatchResult>(`/jobs/match/${resumeId}`, {
      method: 'POST',
      body: JSON.stringify({ title, job_description: jd }),
    });
    setResult(data);
  };

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold text-slate-900">Job Matching Dashboard</h1>
      <form onSubmit={handleMatch} className="bg-white rounded-xl border border-slate-200 p-6 space-y-4">
        <input
          type="text"
          required
          value={resumeId}
          onChange={(e) => setResumeId(e.target.value)}
          placeholder="Resume ID"
          className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
        />
        <input
          type="text"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="Target Job Title"
          className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
        />
        <textarea
          required
          rows={5}
          value={jd}
          onChange={(e) => setJd(e.target.value)}
          placeholder="Paste the job description..."
          className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
        />
        <button
          type="submit"
          className="px-4 py-2 bg-indigo-600 text-white rounded-lg text-sm font-medium hover:bg-indigo-700"
        >
          Analyze Job Match
        </button>
      </form>

      {result && (
        <div className="bg-white rounded-xl border border-slate-200 p-6 space-y-4">
          <div className="grid grid-cols-2 gap-4">
            <div className="p-4 bg-slate-50 rounded-lg">
              <p className="text-xs text-slate-500">Semantic Similarity</p>
              <p className="text-2xl font-bold text-indigo-600">{result.similarity_score}%</p>
            </div>
            <div className="p-4 bg-slate-50 rounded-lg">
              <p className="text-xs text-slate-500">Skill Coverage</p>
              <p className="text-2xl font-bold text-emerald-600">{result.skill_coverage}%</p>
            </div>
          </div>
          <p className="text-xs text-slate-500">{result.disclaimer}</p>
        </div>
      )}
    </div>
  );
}
