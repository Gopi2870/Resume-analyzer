import React, { useState } from 'react';
import { apiRequest } from '../services/api';

export function AICareerAssistantPage(): React.ReactElement {
  const [bullet, setBullet] = useState('');
  const [improved, setImproved] = useState('');

  const handleImprove = async (e: React.FormEvent) => {
    e.preventDefault();
    const res = await apiRequest<{ improved_bullet: string }>('/ai/bullets', {
      method: 'POST',
      body: JSON.stringify({ bullet }),
    });
    setImproved(res.improved_bullet);
  };

  return (
    <div className="max-w-3xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold text-slate-900">AI Career Assistant</h1>
      <form onSubmit={handleImprove} className="bg-white rounded-xl border border-slate-200 p-6 space-y-4">
        <label className="block text-sm font-medium text-slate-700">
          Improve a Resume Bullet Point (Truthful Rewriting)
        </label>
        <textarea
          rows={3}
          required
          value={bullet}
          onChange={(e) => setBullet(e.target.value)}
          placeholder="Built REST APIs for user authentication..."
          className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
        />
        <button
          type="submit"
          className="px-4 py-2 bg-indigo-600 text-white rounded-lg text-sm font-medium hover:bg-indigo-700"
        >
          Improve Bullet Point
        </button>
      </form>
      {improved && (
        <div className="bg-emerald-50 border border-emerald-200 rounded-xl p-5 text-sm text-emerald-900">
          <p className="font-semibold mb-1">Suggested Improvement:</p>
          <p>{improved}</p>
        </div>
      )}
    </div>
  );
}
