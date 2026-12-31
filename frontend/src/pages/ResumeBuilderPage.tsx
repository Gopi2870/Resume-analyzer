import React, { useState } from 'react';

export function ResumeBuilderPage(): React.ReactElement {
  const [name, setName] = useState('');
  const [summary, setSummary] = useState('');
  const [skills, setSkills] = useState('');
  const [experience, setExperience] = useState('');

  return (
    <div className="max-w-5xl mx-auto grid grid-cols-1 md:grid-cols-2 gap-6">
      <div className="bg-white rounded-xl border border-slate-200 p-6 space-y-4">
        <h1 className="text-xl font-bold text-slate-900">Resume Builder</h1>
        <input
          type="text"
          value={name}
          onChange={(e) => setName(e.target.value)}
          placeholder="Full Name"
          className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
        />
        <textarea
          rows={3}
          value={summary}
          onChange={(e) => setSummary(e.target.value)}
          placeholder="Professional Summary"
          className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
        />
        <input
          type="text"
          value={skills}
          onChange={(e) => setSkills(e.target.value)}
          placeholder="Skills (comma-separated)"
          className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
        />
        <textarea
          rows={4}
          value={experience}
          onChange={(e) => setExperience(e.target.value)}
          placeholder="Experience"
          className="w-full px-3 py-2 border border-slate-300 rounded-lg text-sm"
        />
      </div>
      <div className="bg-white rounded-xl border border-slate-200 p-6 space-y-3">
        <h2 className="text-lg font-bold text-slate-900">{name || 'Your Name'}</h2>
        <p className="text-sm text-slate-700">{summary || 'Professional summary preview...'}</p>
        {skills && (
          <div>
            <h3 className="text-xs font-semibold uppercase text-slate-500">Skills</h3>
            <p className="text-sm text-slate-700">{skills}</p>
          </div>
        )}
        {experience && (
          <div>
            <h3 className="text-xs font-semibold uppercase text-slate-500">Experience</h3>
            <p className="text-sm text-slate-700 whitespace-pre-wrap">{experience}</p>
          </div>
        )}
      </div>
    </div>
  );
}
