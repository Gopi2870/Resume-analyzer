import React, { useState } from 'react';
import { apiRequest } from '../services/api';

export function MockInterviewPage(): React.ReactElement {
  const [role, setRole] = useState('Backend Developer');
  const [questions, setQuestions] = useState<Array<{ category: string; question: string }>>([]);
  const [answer, setAnswer] = useState('');

  const loadQuestions = async () => {
    const res = await apiRequest<{ questions: Array<{ category: string; question: string }> }>(
      '/ai/interview-questions',
      {
        method: 'POST',
        body: JSON.stringify({ target_role: role, skills: ['Python', 'FastAPI', 'PostgreSQL'] }),
      }
    );
    setQuestions(res.questions);
  };

  return (
    <div className="max-w-3xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold text-slate-900">Mock Interview Practice</h1>
      <div className="bg-white rounded-xl border border-slate-200 p-6 space-y-4">
        <div className="flex gap-3">
          <input
            type="text"
            value={role}
            onChange={(e) => setRole(e.target.value)}
            className="flex-1 px-3 py-2 border border-slate-300 rounded-lg text-sm"
          />
          <button
            onClick={loadQuestions}
            className="px-4 py-2 bg-indigo-600 text-white rounded-lg text-sm font-medium hover:bg-indigo-700"
          >
            Start Session
          </button>
        </div>
        {questions[0] && (
          <div className="p-4 bg-slate-50 rounded-lg space-y-3">
            <p className="text-xs font-semibold text-indigo-600">{questions[0].category}</p>
            <p className="text-sm font-medium text-slate-900">{questions[0].question}</p>
            <textarea
              rows={4}
              value={answer}
              onChange={(e) => setAnswer(e.target.value)}
              placeholder="Type your STAR-method response..."
              className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm bg-white"
            />
          </div>
        )}
      </div>
    </div>
  );
}
