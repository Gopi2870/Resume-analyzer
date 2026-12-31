import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { apiRequest } from '../services/api';

interface ResumeItem {
  id: string;
  title: string;
  current_version: number;
  updated_at: string;
}

export function ResumeLibraryPage(): React.ReactElement {
  const [resumes, setResumes] = useState<ResumeItem[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    apiRequest<ResumeItem[]>('/resumes')
      .then(setResumes)
      .finally(() => setLoading(false));
  }, []);

  const handleDelete = async (id: string) => {
    await apiRequest(`/resumes/${id}`, { method: 'DELETE' });
    setResumes((prev) => prev.filter((r) => r.id !== id));
  };

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold text-slate-900">Resume Library</h1>
        <Link
          to="/resumes/upload"
          className="px-4 py-2 bg-indigo-600 text-white rounded-lg text-sm font-medium hover:bg-indigo-700"
        >
          Upload Resume
        </Link>
      </div>
      {loading ? (
        <p className="text-sm text-slate-500">Loading resumes...</p>
      ) : resumes.length === 0 ? (
        <div className="bg-white rounded-xl border border-slate-200 p-8 text-center text-sm text-slate-600">
          No resumes uploaded yet. Upload your first resume to get started.
        </div>
      ) : (
        <div className="grid gap-4">
          {resumes.map((r) => (
            <div
              key={r.id}
              className="bg-white rounded-xl border border-slate-200 p-5 flex items-center justify-between"
            >
              <div>
                <Link to={`/resumes/${r.id}`} className="font-semibold text-slate-900 hover:text-indigo-600">
                  {r.title}
                </Link>
                <p className="text-xs text-slate-500">Version {r.current_version}</p>
              </div>
              <div className="flex items-center gap-3 text-sm">
                <Link to={`/resumes/${r.id}`} className="text-indigo-600 hover:underline">
                  Preview
                </Link>
                <button onClick={() => handleDelete(r.id)} className="text-rose-600 hover:underline">
                  Delete
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
