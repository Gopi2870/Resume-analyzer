import React from 'react';
import { Link, Outlet } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';

export function DashboardLayout(): React.ReactElement {
  const { user, logout } = useAuth();

  return (
    <div className="min-h-screen bg-slate-50 flex">
      <aside className="w-64 bg-white border-r border-slate-200 p-6 hidden md:flex flex-col justify-between">
        <div>
          <Link to="/dashboard" className="text-lg font-bold text-indigo-600 block mb-8">
            ResumeAI
          </Link>
          <nav className="space-y-1 text-sm">
            <Link to="/dashboard" className="block px-3 py-2 rounded-lg text-slate-700 hover:bg-slate-100">
              Dashboard
            </Link>
            <Link to="/resumes" className="block px-3 py-2 rounded-lg text-slate-700 hover:bg-slate-100">
              Resumes
            </Link>
            <Link to="/ats" className="block px-3 py-2 rounded-lg text-slate-700 hover:bg-slate-100">
              ATS Score
            </Link>
            <Link to="/jobs" className="block px-3 py-2 rounded-lg text-slate-700 hover:bg-slate-100">
              Job Matching
            </Link>
            <Link to="/assistant" className="block px-3 py-2 rounded-lg text-slate-700 hover:bg-slate-100">
              AI Assistant
            </Link>
            <Link to="/profile" className="block px-3 py-2 rounded-lg text-slate-700 hover:bg-slate-100">
              Profile
            </Link>
          </nav>
        </div>
        <div className="pt-4 border-t border-slate-200 text-xs text-slate-600">
          <p className="font-medium text-slate-900 truncate">{user?.full_name}</p>
          <p className="truncate mb-3">{user?.email}</p>
          <button
            onClick={logout}
            className="w-full py-1.5 px-3 rounded-lg border border-slate-300 text-slate-700 hover:bg-slate-100"
          >
            Sign Out
          </button>
        </div>
      </aside>
      <main className="flex-1 p-6 md:p-8 overflow-y-auto">
        <Outlet />
      </main>
    </div>
  );
}
