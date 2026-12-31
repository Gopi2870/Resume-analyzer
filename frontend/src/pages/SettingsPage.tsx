import React, { useState } from 'react';

export function SettingsPage(): React.ReactElement {
  const [darkMode, setDarkMode] = useState(false);

  return (
    <div className="max-w-2xl mx-auto bg-white rounded-xl border border-slate-200 p-6 space-y-4">
      <h1 className="text-xl font-bold text-slate-900">Settings</h1>
      <label className="flex items-center justify-between text-sm text-slate-700">
        <span>Enable Dark Mode</span>
        <input
          type="checkbox"
          checked={darkMode}
          onChange={(e) => setDarkMode(e.target.checked)}
          className="h-4 w-4 accent-indigo-600"
        />
      </label>
    </div>
  );
}
