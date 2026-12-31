export interface ResumeTemplate {
  id: 'modern' | 'classic' | 'minimalist';
  name: string;
  description: string;
  containerClass: string;
  headingClass: string;
}

export const RESUME_TEMPLATES: ResumeTemplate[] = [
  {
    id: 'modern',
    name: 'Modern SaaS',
    description: 'Clean indigo accents with structured section dividers.',
    containerClass: 'bg-white border-t-4 border-indigo-600 p-8 rounded-xl shadow-sm',
    headingClass: 'text-2xl font-bold text-slate-900 tracking-tight',
  },
  {
    id: 'classic',
    name: 'Classic Executive',
    description: 'Traditional serif typography suited for formal roles.',
    containerClass: 'bg-white border border-slate-300 p-8 font-serif',
    headingClass: 'text-2xl font-bold text-slate-900 border-b border-slate-300 pb-2',
  },
  {
    id: 'minimalist',
    name: 'Minimalist',
    description: 'High-whitespace layout focused on readability.',
    containerClass: 'bg-white p-8 border border-slate-100',
    headingClass: 'text-xl font-semibold text-slate-800',
  },
];
