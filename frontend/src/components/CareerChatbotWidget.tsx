import React, { useState } from 'react';
import { apiRequest } from '../services/api';

interface ChatTurn {
  role: 'user' | 'assistant';
  text: string;
}

export function CareerChatbotWidget(): React.ReactElement {
  const [input, setInput] = useState('');
  const [turns, setTurns] = useState<ChatTurn[]>([]);

  const handleSend = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim()) return;
    const msg = input.trim();
    setTurns((prev) => [...prev, { role: 'user', text: msg }]);
    setInput('');
    const res = await apiRequest<{ reply: string }>('/ai/chat', {
      method: 'POST',
      body: JSON.stringify({ message: msg }),
    });
    setTurns((prev) => [...prev, { role: 'assistant', text: res.reply }]);
  };

  return (
    <div className="bg-white rounded-xl border border-slate-200 p-4 space-y-3">
      <h2 className="text-sm font-semibold text-slate-900">AI Career Chat</h2>
      <div className="space-y-2 max-h-60 overflow-y-auto text-sm">
        {turns.map((t, idx) => (
          <div
            key={idx}
            className={`p-2.5 rounded-lg ${
              t.role === 'user' ? 'bg-indigo-50 text-indigo-900 ml-6' : 'bg-slate-50 text-slate-800 mr-6'
            }`}
          >
            {t.text}
          </div>
        ))}
      </div>
      <form onSubmit={handleSend} className="flex gap-2">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Ask about ATS, bullets, or skills..."
          className="flex-1 px-3 py-2 border border-slate-300 rounded-lg text-sm"
        />
        <button
          type="submit"
          className="px-4 py-2 bg-indigo-600 text-white rounded-lg text-sm font-medium hover:bg-indigo-700"
        >
          Send
        </button>
      </form>
    </div>
  );
}
