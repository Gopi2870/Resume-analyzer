import React from 'react';
import { Link } from 'react-router-dom';

const PLANS = [
  { name: 'Starter', price: '$0', features: ['3 Resume Uploads', 'Basic NLP Extraction', 'ATS Score Estimate'] },
  { name: 'Pro', price: '$19/mo', features: ['Unlimited Resumes', 'Job Description Matching', 'AI Career Assistant'] },
  { name: 'Team', price: '$49/mo', features: ['Admin Dashboard', 'Team Analytics', 'Priority Support'] },
];

export function PricingPage(): React.ReactElement {
  return (
    <div className="min-h-screen bg-slate-50 py-16 px-6">
      <div className="max-w-5xl mx-auto text-center mb-12">
        <h1 className="text-3xl font-bold text-slate-900 mb-2">Simple, Transparent Pricing</h1>
        <p className="text-slate-600 text-sm">Start free and upgrade as your job search scales.</p>
      </div>
      <div className="max-w-5xl mx-auto grid grid-cols-1 md:grid-cols-3 gap-6">
        {PLANS.map((plan) => (
          <div key={plan.name} className="bg-white rounded-2xl border border-slate-200 p-6 flex flex-col justify-between">
            <div>
              <h2 className="text-lg font-semibold text-slate-900">{plan.name}</h2>
              <p className="text-3xl font-bold text-indigo-600 my-4">{plan.price}</p>
              <ul className="space-y-2 text-sm text-slate-600 mb-6">
                {plan.features.map((f) => (
                  <li key={f}>• {f}</li>
                ))}
              </ul>
            </div>
            <Link
              to="/register"
              className="block text-center py-2.5 bg-indigo-600 text-white rounded-lg text-sm font-medium hover:bg-indigo-700"
            >
              Choose {plan.name}
            </Link>
          </div>
        ))}
      </div>
    </div>
  );
}
