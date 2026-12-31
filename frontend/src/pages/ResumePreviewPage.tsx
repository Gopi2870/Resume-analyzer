import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { apiRequest } from '../services/api';

interface ResumeDetail {
  id: string;
  title: string;
  current_version: number;
  versions: Array<{ id: string; version_number: number; raw_text: string }>;
}

export function ResumePreviewPage(): React.ReactElement {
  const { id } = useParams<{ id: string }>();
  const [resume, setResume] = useState<ResumeDetail | null>(null);

  useEffect(() => {
    if (id) {
      apiRequest<ResumeDetail>(`/resumes/${id}`).then(setResume);
    }
  }, [id]);

  if (!resume) {
    return <p className="text-sm text-slate-500">Loading resume preview...</p>;
  }

  const latest = resume.versions[resume.versions.length - 1];

  return (
    <div className="max-w-4xl mx-auto bg-white rounded-xl border border-slate-200 p-6 space-y-4">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">{resume.title}</h1>
        <p className="text-xs text-slate-500">Version {resume.current_version}</p>
      </div>
      <pre className="whitespace-pre-wrap text-sm text-slate-700 bg-slate-50 p-4 rounded-lg border border-slate-200">
        {latest?.raw_text || 'No extracted text available.'}
      </pre>
    </div>
  );
}
