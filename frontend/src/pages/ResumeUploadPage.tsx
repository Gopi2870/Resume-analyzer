import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { apiRequest } from '../services/api';

export function ResumeUploadPage(): React.ReactElement {
  const navigate = useNavigate();
  const [title, setTitle] = useState('');
  const [file, setFile] = useState<File | null>(null);
  const [error, setError] = useState('');
  const [uploading, setUploading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!file) {
      setError('Please select a PDF, DOCX, or TXT file.');
      return;
    }
    setError('');
    setUploading(true);
    try {
      const formData = new FormData();
      formData.append('file', file);
      formData.append('title', title || file.name.replace(/\.[^.]+$/, ''));
      const created = await apiRequest<{ id: string }>('/resumes/upload', {
        method: 'POST',
        body: formData,
      });
      navigate(`/resumes/${created.id}`);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Upload failed');
    } finally {
      setUploading(false);
    }
  };

  return (
    <div className="max-w-2xl mx-auto bg-white rounded-xl border border-slate-200 p-6">
      <h1 className="text-xl font-bold text-slate-900 mb-2">Upload Resume</h1>
      <p className="text-sm text-slate-600 mb-6">
        Supported formats: PDF, DOCX, TXT (max 10 MB).
      </p>
      {error && (
        <div className="mb-4 p-3 rounded-lg bg-rose-50 border border-rose-200 text-rose-700 text-sm">
          {error}
        </div>
      )}
      <form onSubmit={handleSubmit} className="space-y-4">
        <div>
          <label className="block text-sm font-medium text-slate-700 mb-1">Resume Title</label>
          <input
            type="text"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            placeholder="e.g. Senior Backend Engineer 2026"
            className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
          />
        </div>
        <div className="border-2 border-dashed border-slate-300 rounded-xl p-8 text-center">
          <input
            type="file"
            accept=".pdf,.docx,.txt"
            onChange={(e) => setFile(e.target.files?.[0] || null)}
            className="block w-full text-sm text-slate-600"
          />
          {file && <p className="mt-2 text-xs text-indigo-600 font-medium">{file.name}</p>}
        </div>
        <button
          type="submit"
          disabled={uploading}
          className="w-full py-2.5 bg-indigo-600 text-white rounded-lg text-sm font-medium hover:bg-indigo-700 disabled:opacity-50"
        >
          {uploading ? 'Uploading & Parsing...' : 'Upload & Parse Resume'}
        </button>
      </form>
    </div>
  );
}
