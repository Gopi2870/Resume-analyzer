import React, { useEffect, useState } from 'react';
import { apiRequest } from '../services/api';

export function AdminDashboardPage(): React.ReactElement {
  const [stats, setStats] = useState<{ total_users: number; total_resumes: number } | null>(null);

  useEffect(() => {
    apiRequest<{ total_users: number; total_resumes: number }>('/admin/stats')
      .then(setStats)
      .catch(() => setStats(null));
  }, []);

  return (
    <div className="max-w-5xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold text-slate-900">Admin Dashboard</h1>
      {stats ? (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="bg-white rounded-xl border border-slate-200 p-6">
            <p className="text-xs text-slate-500">Total Users</p>
            <p className="text-3xl font-bold text-slate-900">{stats.total_users}</p>
          </div>
          <div className="bg-white rounded-xl border border-slate-200 p-6">
            <p className="text-xs text-slate-500">Total Resumes</p>
            <p className="text-3xl font-bold text-indigo-600">{stats.total_resumes}</p>
          </div>
        </div>
      ) : (
        <div className="bg-white rounded-xl border border-slate-200 p-6 text-sm text-slate-600">
          Admin metrics unavailable (requires admin role).
        </div>
      )}
    </div>
  );
}
