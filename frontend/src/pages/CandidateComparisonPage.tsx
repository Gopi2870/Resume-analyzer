import React, { useState } from 'react';
import { apiRequest } from '../services/api';
import { ScoreGauge } from '../components/ui/ScoreGauge';

interface CandidateResult {
  candidate_name: string;
  ats_score: number;
  match_score: number;
  matched_skills: string[];
  missing_skills: string[];
}

export function CandidateComparisonPage(): React.ReactElement {
  const [jd, setJd] = useState('');
  const [candidateA, setCandidateA] = useState('');
  const [candidateB, setCandidateB] = useState('');
  const [results, setResults] = useState<CandidateResult[]>([]);

  const handleCompare = async (e: React.FormEvent) => {
    e.preventDefault();
    const res = await apiRequest<{ candidates: CandidateResult[] }>('/bulk/evaluate', {
      method: 'POST',
      body: JSON.stringify({
        job_description: jd,
        candidates: [
          { candidate_name: 'Candidate A', resume_text: candidateA },
          { candidate_name: 'Candidate B', resume_text: candidateB },
        ],
      }),
    });
    setResults(res.candidates);
  };

  return (
    <div className="max-w-5xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold text-slate-900">Candidate Comparison</h1>
      <form onSubmit={handleCompare} className="bg-white rounded-xl border border-slate-200 p-6 space-y-4">
        <textarea
          required
          rows={3}
          value={jd}
          onChange={(e) => setJd(e.target.value)}
          placeholder="Target Job Description..."
          className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
        />
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <textarea
            required
            rows={5}
            value={candidateA}
            onChange={(e) => setCandidateA(e.target.value)}
            placeholder="Paste Candidate A Resume Text..."
            className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
          />
          <textarea
            required
            rows={5}
            value={candidateB}
            onChange={(e) => setCandidateB(e.target.value)}
            placeholder="Paste Candidate B Resume Text..."
            className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
          />
        </div>
        <button
          type="submit"
          className="px-4 py-2 bg-indigo-600 text-white rounded-lg text-sm font-medium hover:bg-indigo-700"
        >
          Compare Candidates
        </button>
      </form>
      {results.length > 0 && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {results.map((r) => (
            <div key={r.candidate_name} className="bg-white rounded-xl border border-slate-200 p-5 space-y-3">
              <h2 className="font-semibold text-slate-900">{r.candidate_name}</h2>
              <ScoreGauge score={r.match_score} label="Combined Match Score" />
              <p className="text-xs text-slate-600">
                Matched: {r.matched_skills.join(', ') || 'None'}
              </p>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
