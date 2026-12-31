import React, { useState } from 'react';
import { apiRequest } from '../services/api';

interface RoadmapStep {
  phase: string;
  focus: string;
  deliverable: string;
}

export function LearningRoadmapPage(): React.ReactElement {
  const [role, setRole] = useState('AI/ML Engineer');
  const [missingSkills, setMissingSkills] = useState('PyTorch, Kubernetes');
  const [steps, setSteps] = useState<RoadmapStep[]>([]);

  const handleGenerate = async (e: React.FormEvent) => {
    e.preventDefault();
    const res = await apiRequest<{ roadmap: RoadmapStep[] }>('/ai/roadmap', {
      method: 'POST',
      body: JSON.stringify({
        target_role: role,
        missing_skills: missingSkills.split(',').map((s) => s.trim()).filter(Boolean),
      }),
    });
    setSteps(res.roadmap);
  };

  return (
    <div className="max-w-3xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold text-slate-900">Personalized Learning Roadmap</h1>
      <form onSubmit={handleGenerate} className="bg-white rounded-xl border border-slate-200 p-6 space-y-4">
        <input
          type="text"
          value={role}
          onChange={(e) => setRole(e.target.value)}
          placeholder="Target Role"
          className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
        />
        <input
          type="text"
          value={missingSkills}
          onChange={(e) => setMissingSkills(e.target.value)}
          placeholder="Missing skills (comma-separated)"
          className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
        />
        <button
          type="submit"
          className="px-4 py-2 bg-indigo-600 text-white rounded-lg text-sm font-medium hover:bg-indigo-700"
        >
          Generate Roadmap
        </button>
      </form>
      <div className="space-y-3">
        {steps.map((s) => (
          <div key={s.phase} className="bg-white rounded-xl border border-slate-200 p-4">
            <span className="text-xs font-semibold text-indigo-600">{s.phase}</span>
            <h2 className="font-medium text-slate-900">{s.focus}</h2>
            <p className="text-xs text-slate-600 mt-1">{s.deliverable}</p>
          </div>
        ))}
      </div>
    </div>
  );
}
