import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { apiRequest } from '../services/api';

interface RoleRec {
  role: string;
  coverage: number;
  matched_skills: string[];
  missing_skills: string[];
}

export function SkillGapAnalysisPage(): React.ReactElement {
  const { id } = useParams<{ id: string }>();
  const [roles, setRoles] = useState<RoleRec[]>([]);

  useEffect(() => {
    if (id) {
      apiRequest<{ recommendations: RoleRec[] }>(`/jobs/recommendations/${id}`).then((d) =>
        setRoles(d.recommendations)
      );
    }
  }, [id]);

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold text-slate-900">Skill Gap & Role Suitability</h1>
      <div className="grid gap-4">
        {roles.map((r) => (
          <div key={r.role} className="bg-white rounded-xl border border-slate-200 p-5 space-y-2">
            <div className="flex items-center justify-between">
              <h2 className="font-semibold text-slate-900">{r.role}</h2>
              <span className="text-sm font-bold text-indigo-600">{r.coverage}% match</span>
            </div>
            <p className="text-xs text-slate-600">
              Missing skills: {r.missing_skills.length ? r.missing_skills.join(', ') : 'None'}
            </p>
          </div>
        ))}
      </div>
    </div>
  );
}
