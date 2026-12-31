import React, { useState } from 'react';
import { apiRequest } from '../services/api';

export function CoverLetterGeneratorPage(): React.ReactElement {
  const [company, setCompany] = useState('');
  const [role, setRole] = useState('');
  const [skills, setSkills] = useState('Python, FastAPI, PostgreSQL');
  const [letter, setLetter] = useState('');

  const handleGenerate = async (e: React.FormEvent) => {
    e.preventDefault();
    const res = await apiRequest<{ cover_letter: string }>('/ai/cover-letter', {
      method: 'POST',
      body: JSON.stringify({
        company,
        target_role: role,
        matched_skills: skills.split(',').map((s) => s.trim()).filter(Boolean),
      }),
    });
    setLetter(res.cover_letter);
  };

  return (
    <div className="max-w-3xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold text-slate-900">Cover Letter Generator</h1>
      <form onSubmit={handleGenerate} className="bg-white rounded-xl border border-slate-200 p-6 space-y-4">
        <input
          type="text"
          required
          value={company}
          onChange={(e) => setCompany(e.target.value)}
          placeholder="Company Name"
          className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
        />
        <input
          type="text"
          required
          value={role}
          onChange={(e) => setRole(e.target.value)}
          placeholder="Target Role"
          className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
        />
        <input
          type="text"
          value={skills}
          onChange={(e) => setSkills(e.target.value)}
          placeholder="Comma-separated verified skills"
          className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
        />
        <button
          type="submit"
          className="px-4 py-2 bg-indigo-600 text-white rounded-lg text-sm font-medium hover:bg-indigo-700"
        >
          Generate Cover Letter
        </button>
      </form>
      {letter && (
        <pre className="whitespace-pre-wrap bg-white rounded-xl border border-slate-200 p-6 text-sm text-slate-700">
          {letter}
        </pre>
      )}
    </div>
  );
}
