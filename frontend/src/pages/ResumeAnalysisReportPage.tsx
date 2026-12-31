import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { apiRequest } from '../services/api';

interface AnalysisPayload {
  resume_id: string;
  analysis: {
    skills: Array<{ name: string; category: string }>;
    experience: Array<{ title_line: string; start_date: string; end_date: string }>;
    education: Array<{ degree: string; year: string; raw: string }>;
    word_count: number;
  };
}

export function ResumeAnalysisReportPage(): React.ReactElement {
  const { id } = useParams<{ id: string }>();
  const [report, setReport] = useState<AnalysisPayload | null>(null);

  useEffect(() => {
    if (id) {
      apiRequest<AnalysisPayload>(`/analysis/${id}`, { method: 'POST' }).then(setReport);
    }
  }, [id]);

  if (!report) {
    return <p className="text-sm text-slate-500">Running NLP analysis...</p>;
  }

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold text-slate-900">Resume Analysis Report</h1>
      <div className="bg-white rounded-xl border border-slate-200 p-6">
        <h2 className="font-semibold text-slate-900 mb-3">
          Extracted Skills ({report.analysis.skills.length})
        </h2>
        <div className="flex flex-wrap gap-2">
          {report.analysis.skills.map((s) => (
            <span
              key={s.name}
              className="px-2.5 py-1 rounded-full text-xs font-medium bg-indigo-50 text-indigo-700"
            >
              {s.name}
            </span>
          ))}
        </div>
      </div>
      <div className="bg-white rounded-xl border border-slate-200 p-6">
        <h2 className="font-semibold text-slate-900 mb-3">Experience</h2>
        <ul className="space-y-2 text-sm text-slate-700">
          {report.analysis.experience.map((e, idx) => (
            <li key={idx}>
              <span className="font-medium">{e.title_line}</span> ({e.start_date} – {e.end_date})
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}
