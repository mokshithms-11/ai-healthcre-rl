import React, { useState, useEffect } from 'react';
import PatientForm from './components/PatientForm';
import ResultCard  from './components/ResultCard';
import Dashboard   from './components/Dashboard';
import { getRecommendation, checkHealth } from './services/api';

export default function App() {
  const [result,   setResult]   = useState(null);
  const [loading,  setLoading]  = useState(false);
  const [error,    setError]    = useState('');
  const [history,  setHistory]  = useState([]);
  const [tab,      setTab]      = useState('form');
  const [apiOk,    setApiOk]    = useState(null);

  useEffect(() => {
    checkHealth()
      .then(() => setApiOk(true))
      .catch(() => setApiOk(false));
  }, []);

  const handleSubmit = async (data) => {
    setLoading(true);
    setError('');
    try {
      const res = await getRecommendation(data);
      setResult(res);
      setHistory(prev => [...prev, res]);
      setTab('result');
    } catch {
      setError('Cannot reach backend. Ensure Flask is running on port 5001.');
    } finally {
      setLoading(false);
    }
  };

  const tabs = [
    { id: 'form',      label: '📋 Patient Form' },
    { id: 'result',    label: '📄 Result'       },
    { id: 'dashboard', label: '📊 Dashboard'    },
  ];

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-gradient-to-r from-blue-700 to-indigo-600 text-white px-6 py-5 shadow-lg">
        <div className="max-w-3xl mx-auto flex items-center justify-between">
          <div>
            <h1 className="text-xl font-bold">🏥 AI Healthcare RL System</h1>
            <p className="text-xs opacity-75 mt-0.5">
              Personalized Treatment Recommendation · Reinforcement Learning
            </p>
          </div>
          <div className={`text-xs font-semibold px-3 py-1 rounded-full ${
            apiOk === null ? 'bg-white/20 text-white' :
            apiOk          ? 'bg-green-400 text-white' :
                             'bg-red-400 text-white'
          }`}>
            {apiOk === null ? '⏳ Checking' : apiOk ? '🟢 API Online' : '🔴 API Offline'}
          </div>
        </div>
      </div>

      <div className="max-w-3xl mx-auto px-4 py-6">
        {/* Tabs */}
        <div className="flex gap-2 mb-6">
          {tabs.map(({ id, label }) => (
            <button key={id} onClick={() => setTab(id)}
              className={`px-4 py-2 rounded-lg text-sm font-semibold transition-all ${
                tab === id
                  ? 'bg-blue-600 text-white shadow-sm'
                  : 'bg-white text-gray-600 border border-gray-200 hover:border-blue-400'
              }`}>
              {label}
            </button>
          ))}
        </div>

        {/* Error banner */}
        {error && (
          <div className="bg-red-50 border border-red-200 text-red-700 rounded-lg px-4 py-3 text-sm mb-4">
            ❌ {error}
          </div>
        )}

        {/* Content */}
        {tab === 'form' && <PatientForm onSubmit={handleSubmit} loading={loading} />}

        {tab === 'result' && (
          result
            ? <ResultCard result={result} />
            : <div className="text-center text-gray-400 py-16 text-sm">
                No result yet — fill the patient form first.
              </div>
        )}

        {tab === 'dashboard' && <Dashboard history={history} />}
      </div>
    </div>
  );
}