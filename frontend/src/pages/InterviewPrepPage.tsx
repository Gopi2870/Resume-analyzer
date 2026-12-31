import React, { useState } from 'react';
import { apiRequest } from '../services/api';

export function InterviewPrepPage(): React.ReactElement {
  const [role, setRole] = useState('Full Stack Developer');
  const [skills, setSkills] = useState('React, TypeScript, Python');
  const [questions, setQuestions] = useState<Array<{ category: string; question: string }>>([]);

  const handleGenerate = async (e: React.FormEvent) => {
    e.preventDefault();
    const res = await apiRequest<{ questions: Array<{ category: string; question: string }> }>(
      '/ai/interview-questions',
      {
        method: 'POST',
        body: JSON.stringify({
          target_role: role,
          skills: skills.split(',').map((s) => s.trim()).filter(Boolean),
        }),
      }
    );
    setQuestions(res.questions);
  };

  return (
    <div className="max-w-3xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold text-slate-900">Interview Preparation</h1>
      <form onSubmit={handleGenerate} className="bg-white rounded-xl border border-slate-200 p-6 space-y-4">
        <input
          type="text"
          required
          value={role}
          onChange={(e) => setRole(e.target.value)}
          className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
        />
        <input
          type="text"
          value={skills}
          onChange={(e) => setSkills(e.target.value)}
          className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
        />
        <button
          type="submit"
          className="px-4 py-2 bg-indigo-600 text-white rounded-lg text-sm font-medium hover:bg-indigo-700"
        >
          Generate Practice Questions
        </button>
      </form>
      <div className="space-y-3">
        {questions.map((q, idx) => (
          <div key={idx} className="bg-white rounded-xl border border-slate-200 p-4">
            <span className="text-xs font-semibold text-indigo-600">{q.category}</span>
            <p className="text-sm text-slate-800 mt-1">{q.question}</p>
          </div>
        ))}
      </div>
    </div>
  );
}
