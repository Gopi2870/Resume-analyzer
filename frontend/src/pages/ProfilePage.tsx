import React, { useState } from 'react';
import { apiRequest } from '../services/api';
import { useAuth } from '../contexts/AuthContext';

export function ProfilePage(): React.ReactElement {
  const { user } = useAuth();
  const [headline, setHeadline] = useState('');
  const [targetRole, setTargetRole] = useState('');
  const [saved, setSaved] = useState(false);

  const handleSave = async (e: React.FormEvent) => {
    e.preventDefault();
    await apiRequest('/users/me/profile', {
      method: 'PUT',
      body: JSON.stringify({ headline, target_role: targetRole }),
    });
    setSaved(true);
  };

  return (
    <div className="max-w-2xl mx-auto bg-white rounded-xl border border-slate-200 p-6">
      <h1 className="text-xl font-bold text-slate-900 mb-4">Profile Settings</h1>
      <p className="text-sm text-slate-600 mb-6">{user?.email}</p>
      {saved && (
        <div className="mb-4 p-3 rounded-lg bg-emerald-50 text-emerald-700 text-sm">
          Profile updated.
        </div>
      )}
      <form onSubmit={handleSave} className="space-y-4">
        <div>
          <label className="block text-sm font-medium text-slate-700 mb-1">Headline</label>
          <input
            type="text"
            value={headline}
            onChange={(e) => setHeadline(e.target.value)}
            placeholder="Senior Software Engineer"
            className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
          />
        </div>
        <div>
          <label className="block text-sm font-medium text-slate-700 mb-1">Target Role</label>
          <input
            type="text"
            value={targetRole}
            onChange={(e) => setTargetRole(e.target.value)}
            placeholder="AI/ML Engineer"
            className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
          />
        </div>
        <button
          type="submit"
          className="px-4 py-2 bg-indigo-600 text-white rounded-lg text-sm font-medium hover:bg-indigo-700"
        >
          Save Changes
        </button>
      </form>
    </div>
  );
}
